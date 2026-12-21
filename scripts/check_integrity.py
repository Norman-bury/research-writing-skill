#!/usr/bin/env python3
"""check_integrity.py — 跨平台技能仓库静态完整性与防污染自检。
检查内容：
  1. 必需核心文件（路由/轨道/体裁/学科/技能/模板/脚本/测试/回归用例）齐备；
  2. 全部 skills/*/SKILL.md 含规范 frontmatter（name + CSO description）；
  3. 关键跨文件路由与门禁契约提及；
  4. 零个人论文数据泄露扫描；
  5. 零正文版本历史冗余词扫描；
  6. 零第三方平台（飞书 / lark-cli）残留扫描；
  7. 仓库内引述路径无断链扫描；
  8. 元数据版本一致（.claude-plugin / .cursor-plugin / CHANGELOG；加 --check-readme-version 时同步核对 README）。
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
    "Makefile",
    ".claude-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
    "hooks/session-start",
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
    "skills/academic-deai/SKILL.md",
    "skills/paper-orchestration/SKILL.md",
    "skills/brainstorming-research/SKILL.md",
    "skills/writing-chapters/SKILL.md",
    "skills/writing-core/SKILL.md",
    "skills/writing-core/references/thesis-deai-and-thinking.md",
    "skills/evidence-driven-writing/SKILL.md",
    "skills/experiment-results-planning/SKILL.md",
    "skills/literature-review/SKILL.md",
    "skills/peer-review/SKILL.md",
    "skills/verification/SKILL.md",
    "skills/figures-python/SKILL.md",
    "skills/writing-medical/SKILL.md",
    "skills/writing-law/SKILL.md",
    "skills/writing-humanities/SKILL.md",
    "templates/project-init/meta.json",
    "templates/project-init/core-facts.md",
    "templates/project-init/kb-index.md",
    "templates/project-init/chapter-memory.md",
    "templates/project-init/voice-profile.md",
    "templates/project-init/source-pool.md",
    "templates/project-init/thinking-map.md",
    "templates/project-init/progress.md",
    "templates/project-init/refs.sample.json",
    "templates/project-init/lock-terms.sample.txt",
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
    "references/refs.json",
    "references/lock-terms.txt",
    "references/sources/doubao-academic-writing",
]

MENTIONS = [
    ("SKILL.md", ["kb-grounding", "academic-deai", "strict", "light", ".paper/", "gate.py"]),
    ("skills/using-research-writing/SKILL.md", ["quick", "project", "strict", "light", "kb-grounding", "academic-deai", "PASS"]),
    ("skills/paper-orchestration/SKILL.md", ["strict", "light", "正文语义写作由主代理完成", ".paper/"]),
    ("skills/kb-grounding/SKILL.md", ["core-facts.md", "kb-index.md", "chapter-memory.md", "voice-profile.md", "T1", "T0"]),
    ("skills/academic-deai/SKILL.md", ["不改", "仅微调", "安全重写", "protected_diff.py", "deai-audit.md", "人工复核项", "跳过的高风险项", "未修改但可疑项"]),
    ("skills/writing-chapters/SKILL.md", ["evidence-driven-writing", "academic-deai", "input-to-output", "Contamination Firewall"]),
    ("skills/peer-review/SKILL.md", ["四遍", "冷读", "PASS", "BLOCKED", "DRAFT_ONLY"]),
    ("skills/verification/SKILL.md", ["check_integrity.py", "gate.py", "protected_diff.py"]),
    ("AGENTS.md", ["kb-grounding", "academic-deai", "check_integrity.py"]),
    ("CLAUDE.md", ["kb-grounding", "academic-deai", "check_integrity.py"]),
]

RE_PERSONAL = re.compile(r"铁岭|龙首山|TSA-Former|垂直摆|2264|99295|654382|218880|地倾斜")
RE_VERSION_BLOAT = re.compile(r"\bv4\b|\bv3\.1\b|升级自|基线\s*tag|遗留兼容|thesis_scan\.py\s+v2")
RE_LARK = re.compile(r"lark-cli|lark_cli|check_lark|飞书", re.I)

VERSION_SCAN_EXCLUDES = {
    "CHANGELOG.md",
    "README.md",
    "README_EN.md",
    "ATTRIBUTION.md",
    "INSTALL.md",
    "check_integrity.py",
    "check_skill_integrity.ps1",
}
TEXT_EXTS = {".md", ".py", ".sh", ".ps1", ".json", ".txt", ".yml", ".yaml"}
RE_BACKTICK_PATH = re.compile(
    r"`((?:skills|tracks|genres|disciplines|templates|scripts|references)/[A-Za-z0-9_./\-]+?\.(?:md|py|json|txt|sh|ps1))`"
)


def iter_repo_text_files(root: Path):
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel_parts = p.relative_to(root).parts
        if any(part in {".git", "__pycache__", ".paper", ".workflow", "tests"} for part in rel_parts):
            continue
        if p.suffix.lower() not in TEXT_EXTS and p.name != "Makefile":
            continue
        yield p


def main():
    ap = argparse.ArgumentParser(description="Verify repository integrity, zero leaks, zero bloat, and zero broken links.")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--check-readme-version", action="store_true", help="Also require README.md/README_EN.md versions to match.")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    fails = []

    # 1. Required files
    for rel in REQ:
        if not (root / rel).exists():
            fails.append(f"missing file: {rel}")

    # 2. Legacy / forbidden paths removed
    for rel in FORBIDDEN_PATHS:
        if (root / rel).exists():
            fails.append(f"legacy path should be removed: {rel}")

    # 3. Regression cases present (>= 5 recommended)
    cases = list((root / "regression" / "cases").glob("*.md"))
    if len(cases) < 3:
        fails.append(f"regression/cases has too few cases ({len(cases)})")

    # 4. All skills/*/SKILL.md frontmatter
    for skill_md in sorted((root / "skills").glob("*/SKILL.md")):
        t = skill_md.read_text(encoding="utf-8")
        rel = skill_md.relative_to(root).as_posix()
        if not re.search(r"^name:\s*\S+", t, re.M):
            fails.append(f"{rel}: missing frontmatter name")
        if not re.search(r"^description:\s*Use\b", t, re.M):
            fails.append(f"{rel}: missing CSO description starting with 'Use'")

    # 5. Required contract mentions
    for rel, keys in MENTIONS:
        p = root / rel
        if not p.exists():
            fails.append(f"cannot inspect missing {rel}")
            continue
        t = p.read_text(encoding="utf-8")
        for k in keys:
            if k not in t:
                fails.append(f"{rel}: missing mention '{k}'")

    # 6. Zero personal leak / zero version bloat / zero Feishu coupling / zero broken links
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

    # 7. Plugin JSON valid & version consistency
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
    print(f"Skill integrity check PASSED. version={vers['CHANGELOG.md']} cases={len(cases)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
