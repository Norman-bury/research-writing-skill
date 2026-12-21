#!/usr/bin/env python3
"""check_integrity.py — 跨平台技能完整性自检（镜像 check_skill_integrity.ps1 的关键断言）。
用法：python3 scripts/check_integrity.py [--root DIR]
检查：必需文件存在、核心 frontmatter、版本一致性（plugin/README/README_EN/CHANGELOG）、
路由与门禁提及、craft/sources/scripts/regression 齐备。失败 exit 1。
"""
import argparse, json, re, sys
from pathlib import Path

REQ = [
    "SKILL.md", "AGENTS.md", "CLAUDE.md", "README.md", "README_EN.md", "CHANGELOG.md", "Makefile",
    "skills/using-research-writing/SKILL.md", "skills/paper-orchestration/SKILL.md",
    "skills/brainstorming-research/SKILL.md", "skills/writing-chapters/SKILL.md",
    "skills/writing-core/SKILL.md", "skills/writing-core/references/thesis-deai-and-thinking.md",
    "skills/evidence-driven-writing/SKILL.md", "skills/evidence-driven-writing/references/gpr-introduction-example.md",
    "skills/experiment-results-planning/SKILL.md", "skills/literature-review/SKILL.md",
    "skills/peer-review/SKILL.md", "skills/verification/SKILL.md", "skills/figures-python/SKILL.md",
    "scripts/gate.py", "scripts/thesis_scan.py", "scripts/cite_number.py", "scripts/protected_diff.py",
    "scripts/coldread_packet.py", "scripts/run_ab.py", "scripts/research_quality_gate.ps1",
    "references/refs.json", "references/lock-terms.txt",
    "references/craft/INDEX.md", "references/craft/intro-axes.md", "references/craft/methods-component.md",
    "references/craft/results-numbers.md", "references/craft/prose-tells-zh.md", "references/craft/prose-tells-en.md",
    "references/craft/rhythm-zh.md", "references/craft/figures-coldread.md", "references/craft/reviewer-response.md",
    "references/sources/INDEX.md", "references/sources/ATTRIBUTION.md",
    "references/sources/zlab-guides/writing-guide-cn.md", "references/sources/yujing-lectures/lecture-03-abstract-and-introduction.md",
    "references/sources/doubao-academic-writing/paper-write-zh/SKILL.md",
    "plan-template/project-overview.md", "plan-template/progress.md", "plan-template/stage-gates.md",
    "plan-template/thinking-map.md", "plan-template/source_pool.md", "plan-template/meta.json",
]
MENTIONS = [
    ("skills/using-research-writing/SKILL.md", ["paper-orchestration", "capability-use audit", "三态"]),
    ("skills/writing-chapters/SKILL.md", ["evidence-driven-writing", "input-to-output", "contamination firewall", "不委派子代理代写"]),
    ("skills/paper-orchestration/SKILL.md", ["plan/task-packets", "Validation commands", "不委派子代理代写"]),
    ("skills/evidence-driven-writing/SKILL.md", ["Evidence Classes", "Mechanism", "cite_number"]),
    ("skills/literature-review/SKILL.md", ["证据", "citation slot"]),
    ("skills/figures-python/SKILL.md", ["data manifest", "mock"]),
    ("skills/verification/SKILL.md", ["check_skill_integrity", "research_quality_gate"]),
    ("skills/peer-review/SKILL.md", ["四遍", "冷读", "PASS/BLOCKED/DRAFT_ONLY"]),
    ("SKILL.md", ["paper-orchestration", "evidence-driven-writing", "experiment-results-planning", "gate.py"]),
    ("AGENTS.md", ["paper-orchestration", "research_quality_gate", "check_integrity.py"]),
    ("CLAUDE.md", ["paper-orchestration", "research_quality_gate"]),
    ("README.md", ["paper-orchestration", "research_quality_gate"]),
    ("README_EN.md", ["paper-orchestration", "research_quality_gate"]),
    ("plan-template/project-overview.md", ["task-packets", "evidence-map"]),
    ("plan-template/progress.md", ["Capability-use audit", "三态"]),
    ("plan-template/stage-gates.md", ["D0", "D5"]),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    a = ap.parse_args()
    root = Path(a.root)
    fails = []
    for rel in REQ:
        if not (root / rel).exists():
            fails.append(f"missing file: {rel}")
    if not list((root / "regression" / "cases").glob("*.md")):
        fails.append("regression/cases empty")
    for rel in ("skills/paper-orchestration/SKILL.md", "skills/evidence-driven-writing/SKILL.md",
                "skills/experiment-results-planning/SKILL.md", "skills/writing-core/SKILL.md"):
        p = root / rel
        if p.exists():
            t = p.read_text(encoding="utf-8")
            if not re.search(r"^name:\s*\S+", t, re.M):
                fails.append(f"{rel}: missing frontmatter name")
            if not re.search(r"description:\s*Use when", t):
                fails.append(f"{rel}: missing CSO description")
    for rel, keys in MENTIONS:
        p = root / rel
        if not p.exists():
            fails.append(f"cannot inspect missing {rel}")
            continue
        t = p.read_text(encoding="utf-8")
        for k in keys:
            if k not in t:
                fails.append(f"{rel}: missing mention '{k}'")
    # version consistency
    vers = {}
    for rel in (".claude-plugin/plugin.json", ".cursor-plugin/plugin.json"):
        p = root / rel
        if p.exists():
            vers[rel] = json.loads(p.read_text(encoding="utf-8")).get("version")
    for rel, rx in (("README.md", r"-\s*版本：([0-9.]+)"), ("README_EN.md", r"-\s*Version:\s*([0-9.]+)")):
        p = root / rel
        if p.exists():
            m = re.search(rx, p.read_text(encoding="utf-8"))
            vers[rel] = m.group(1) if m else None
    ch = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    m = re.search(r"##\s*\[([0-9.]+)\]", ch)
    vers["CHANGELOG"] = m.group(1) if m else None
    if len(set(v for v in vers.values() if v)) != 1:
        fails.append(f"version mismatch: {vers}")
    if fails:
        print("Skill integrity check FAILED:")
        for f in fails:
            print(" -", f)
        return 1
    print(f"Skill integrity check passed. version={vers['CHANGELOG']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
