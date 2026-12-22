#!/usr/bin/env python3
"""check_integrity.py — 跨平台技能仓库静态完整性与防污染自检。
检查内容：
  1. 必需核心文件（10大技能/路由/轨道/体裁/学科/模板/统一CLI/条件Hook/测试/回归用例）齐备；
  2. 已退役旧目录与旧包装脚本彻底清除；
  3. 全部 skills/*/SKILL.md 含规范 frontmatter（name + CSO description）；
  4. 关键跨文件架构契约提及；
  5. 零个人论文数据泄露扫描；
  6. 零正文版本历史冗余词扫描；
  7. 零第三方平台（飞书 / lark-cli）残留扫描；
  8. 仓库内引述路径无断链扫描；
  9. 元数据版本一致（.claude-plugin / .cursor-plugin / CHANGELOG；加 --check-readme-version 时同步核对 README）。
用法：python3 scripts/check_integrity.py [--root DIR] [--check-readme-version]
"""
import argparse
import json
import re
import sys
from pathlib import Path

REQ = [
    "SKILL.md",
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    "CHANGELOG.md",
    ".claude-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
    "hooks/rw_hook.py",
    "hooks/run-hook.cmd",
    "hooks/hooks.json",
    "hooks/hooks-cursor.json",
    "tracks/zh/README.md",
    "tracks/en/README.md",
    "tracks/en/citations/ieee-numeric-format-guide.md",
    "tracks/en/citations/apa7-format-guide.md",
    "tracks/en/citations/mla9-format-guide.md",
    "tracks/en/citations/chicago18-format-guide.md",
    "tracks/en/citations/table-figure-guide.md",
    "tracks/en/guides/literature-review-guide.md",
    "tracks/en/guides/methodology-guide.md",
    "tracks/en/guides/analysis-discussion-guide.md",
    "tracks/en/guides/conclusion-guide.md",
    "tracks/en/guides/format-guide.md",
    "tracks/en/guides/integration-review-guide.md",
    "tracks/en/guides/theoretical-framework-guide.md",
    "tracks/en/guides/verification-guide.md",
    "genres/journal-conf.md",
    "genres/thesis.md",
    "genres/review.md",
    "genres/proposal.md",
    "disciplines/stem.md",
    "disciplines/medical.md",
    "disciplines/law.md",
    "disciplines/hss-empirical.md",
    "disciplines/hss-humanities.md",
    "disciplines/hss-guides/citation-policy-examples.md",
    "disciplines/hss-guides/section-templates.md",
    "skills/using-research-writing/SKILL.md",
    "skills/kb-grounding/SKILL.md",
    "skills/research-planning/SKILL.md",
    "skills/research-planning/references/templates.md",
    "skills/writing-chapters/SKILL.md",
    "skills/literature-synthesis/SKILL.md",
    "skills/literature-synthesis/references/gpr-introduction-example.md",
    "skills/academic-deai/SKILL.md",
    "skills/experiment-and-stats/SKILL.md",
    "skills/figures-and-diagrams/SKILL.md",
    "skills/peer-review-and-revision/SKILL.md",
    "skills/manuscript-delivery/SKILL.md",
    "skills/manuscript-delivery/references/latex-template-parser.md",
    "templates/project-init/meta.json",
    "templates/project-init/core-facts.md",
    "templates/project-init/kb-index.md",
    "templates/project-init/chapter-memory.md",
    "templates/project-init/voice-profile.md",
    "templates/project-init/source-pool.md",
    "templates/project-init/progress.md",
    "templates/project-init/refs.sample.json",
    "templates/project-init/lock-terms.sample.txt",
    "scripts/rw.py",
    "scripts/kb_init.py",
    "scripts/gate.py",
    "scripts/thesis_scan.py",
    "scripts/cite_number.py",
    "scripts/protected_diff.py",
    "scripts/verify_literature.py",
    "scripts/coldread_packet.py",
    "scripts/run_ab.py",
    "scripts/check_integrity.py",
    "references/craft/INDEX.md",
    "references/craft/intro-axes.md",
    "references/craft/methods-component.md",
    "references/craft/results-numbers.md",
    "references/craft/prose-tells-zh.md",
    "references/craft/prose-tells-en.md",
    "references/craft/rhythm-zh.md",
    "references/craft/figures-coldread.md",
    "references/craft/reviewer-response.md",
    "references/sources/INDEX.md",
    "references/sources/ATTRIBUTION.md",
    "references/sources/zlab-guides/writing-guide-cn.md",
    "references/sources/yujing-lectures/lecture-03-abstract-and-introduction.md",
]

FORBIDDEN_PATHS = [
    "modules",
    "plan-template",
    "Makefile",
    "hooks/session-start",
    "references/refs.json",
    "references/lock-terms.txt",
    "references/sources/doubao-academic-writing",
    "templates/project-init/thinking-map.md",
    "scripts/init_plan.sh",
    "scripts/init_plan.ps1",
    "scripts/style_check.sh",
    "scripts/style_check.ps1",
    "scripts/research_quality_gate.ps1",
    "scripts/check_skill_integrity.ps1",
    "skills/literature-review",
    "skills/prompts-collection",
    "skills/environment-setup",
    "skills/writing-medical",
    "skills/writing-law",
    "skills/writing-humanities",
]

MENTIONS = [
    ("SKILL.md", ["kb-grounding", "research-planning", "academic-deai", "strict", "light", ".paper/", "rw.py"]),
    ("skills/using-research-writing/SKILL.md", ["quick", "project", "strict", "light", "kb-grounding", "research-planning", "PASS"]),
    ("skills/kb-grounding/SKILL.md", ["core-facts.md", "kb-index.md", "chapter-memory.md", "voice-profile.md", "T1", "T0", "audit-kb", "digest"]),
    ("skills/research-planning/SKILL.md", ["outline_confirmed", "strict", "light", "正文语义写作由主代理完成", "chapter-memory.md"]),
    ("skills/writing-chapters/SKILL.md", ["literature-synthesis", "academic-deai", "input-to-output", "Contamination Firewall"]),
    ("skills/literature-synthesis/SKILL.md", ["scholar_search.py", "verify-refs", "cite_number.py"]),
    ("skills/academic-deai/SKILL.md", ["不改", "仅微调", "安全重写", "rw.py diff", "deai-audit.md", "人工复核项", "跳过的高风险项", "未修改但可疑项"]),
    ("skills/peer-review-and-revision/SKILL.md", ["PASS", "BLOCKED", "DRAFT_ONLY", "rw.py check", "coldread"]),
    ("skills/manuscript-delivery/SKILL.md", ["DOCX", "LaTeX", "rw.py cite"]),
    ("AGENTS.md", ["kb-grounding", "research-planning", "academic-deai", "rw.py"]),
    ("CLAUDE.md", ["kb-grounding", "research-planning", "academic-deai", "rw.py"]),
]

RE_PERSONAL = re.compile(r"铁岭|龙首山|TSA-Former|垂直摆|2264|99295|654382|218880|地倾斜|倾斜仪示例轴")
RE_VERSION_BLOAT = re.compile(r"\bv4\b|\bv3\.1\b|升级自|基线\s*tag|遗留兼容|thesis_scan\.py\s+v2|thesis_scan\s+v2")
RE_LARK = re.compile(r"lark-cli|lark_cli|check_lark|飞书", re.I)

VERSION_SCAN_EXCLUDES = {
    "CHANGELOG.md",
    "README.md",
    "README_EN.md",
    "ATTRIBUTION.md",
    "INSTALL.md",
    "check_integrity.py",
}
TEXT_EXTS = {".md", ".py", ".sh", ".ps1", ".json", ".txt", ".yml", ".yaml"}
RE_BACKTICK_PATH = re.compile(
    r"`((?:skills|tracks|genres|disciplines|templates|scripts|references|hooks)/[A-Za-z0-9_./\-]+?\.(?:md|py|json|txt|cmd))`"
)


def iter_repo_text_files(root: Path):
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel_parts = p.relative_to(root).parts
        if any(part in {".git", "__pycache__", ".paper", ".workflow", "tests"} for part in rel_parts):
            continue
        if p.suffix.lower() not in TEXT_EXTS:
            continue
        yield p


def main():
    ap = argparse.ArgumentParser(description="Verify repository integrity, zero leaks, zero bloat, and zero broken links.")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--check-readme-version", action="store_true", help="Also require README.md/README_EN.md versions to match.")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    fails = []

    for rel in REQ:
        if not (root / rel).exists():
            fails.append(f"missing file: {rel}")

    for rel in FORBIDDEN_PATHS:
        if (root / rel).exists():
            fails.append(f"legacy path should be removed: {rel}")

    cases = list((root / "regression" / "cases").glob("*.md"))
    if len(cases) < 3:
        fails.append(f"regression/cases has too few cases ({len(cases)})")

    skill_mds = sorted((root / "skills").glob("*/SKILL.md"))
    if len(skill_mds) != 10:
        fails.append(f"expected 10 consolidated skills under skills/, found {len(skill_mds)}")
    for skill_md in skill_mds:
        t = skill_md.read_text(encoding="utf-8")
        rel = skill_md.relative_to(root).as_posix()
        if not re.search(r"^name:\s*\S+", t, re.M):
            fails.append(f"{rel}: missing frontmatter name")
        if not re.search(r"^description:\s*Use\b", t, re.M):
            fails.append(f"{rel}: missing CSO description starting with 'Use'")

    for rel, keys in MENTIONS:
        p = root / rel
        if not p.exists():
            fails.append(f"cannot inspect missing {rel}")
            continue
        t = p.read_text(encoding="utf-8")
        for k in keys:
            if k not in t:
                fails.append(f"{rel}: missing mention '{k}'")

    for p in iter_repo_text_files(root):
        rel = p.relative_to(root).as_posix()
        t = p.read_text(encoding="utf-8", errors="ignore")
        if p.name != "check_integrity.py":
            if RE_PERSONAL.search(t):
                fails.append(f"personal thesis leak in {rel}: {RE_PERSONAL.search(t).group(0)}")
            if RE_LARK.search(t):
                fails.append(f"third-party Feishu/Lark reference in {rel}: {RE_LARK.search(t).group(0)}")
            if p.name not in VERSION_SCAN_EXCLUDES and "references/sources/zlab-guides" not in rel and "references/sources/yujing-lectures" not in rel:
                m_ver = RE_VERSION_BLOAT.search(t)
                if m_ver:
                    fails.append(f"version bloat in {rel}: '{m_ver.group(0)}'")
        if p.suffix == ".md" and "references/sources/" not in rel and p.name not in {"CHANGELOG.md", "README.md", "README_EN.md"}:
            for m in RE_BACKTICK_PATH.finditer(t):
                target = m.group(1)
                if any(ch in target for ch in ("*", "<", ">", "{", "}", "XX")):
                    continue
                if not (root / target).exists() and not (p.parent / target).exists():
                    fails.append(f"broken internal path in {rel}: `{target}`")

    vers = {}
    for rel in (".claude-plugin/plugin.json", ".cursor-plugin/plugin.json"):
        p = root / rel
        if p.exists():
            try:
                vers[rel] = json.loads(p.read_text(encoding="utf-8")).get("version")
            except json.JSONDecodeError as exc:
                fails.append(f"{rel}: invalid JSON ({exc})")
    ch = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    m = re.search(r"##\s*\[([0-9.]+)\]", ch)
    vers["CHANGELOG.md"] = m.group(1) if m else None
    if a.check_readme_version:
        for rel, rx in (("README.md", r"-\s*版本：([0-9.]+)"), ("README_EN.md", r"-\s*Version:\s*([0-9.]+)")):
            p = root / rel
            if p.exists():
                mr = re.search(rx, p.read_text(encoding="utf-8"))
                vers[rel] = mr.group(1) if mr else None
    unique_vers = set(v for v in vers.values() if v)
    if len(unique_vers) != 1 or None in vers.values():
        fails.append(f"version mismatch: {vers}")

    if fails:
        print("Skill integrity check FAILED:")
        for f in fails:
            print(" -", f)
        return 1
    print(f"Skill integrity check PASSED. version={vers['CHANGELOG.md']} skills={len(skill_mds)} cases={len(cases)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
