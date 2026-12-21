#!/usr/bin/env python3
"""gate.py — 阶段门禁（prepare/write/review/status），状态即文件，三态报告。
借鉴 doubao paper-write 的 Makefile 阶段机；不依赖飞书；检查失败改正文而非改检查。"""
import argparse, json, os, re, subprocess, sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
STATES = ("PASS", "BLOCKED", "DRAFT_ONLY")


def wf(project):
    d = Path(project) / ".workflow"
    d.mkdir(parents=True, exist_ok=True)
    return d


def emit(project, stage, ok, reasons, extra=None):
    rec = {"stage": stage, "state": "PASS" if ok else "BLOCKED", "reasons": reasons}
    if extra:
        rec.update(extra)
    p = wf(project) / f"{stage}_check.json"
    p.write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[{stage}] {rec['state']}")
    for r in reasons:
        print("  -", r)
    return ok


def check_prepare(project):
    w = wf(project)
    reasons = []
    meta = w / "meta.json"
    if not meta.exists():
        reasons.append("缺 .workflow/meta.json（lang/discipline/title/outline_confirmed/target_chars）")
    else:
        m = json.loads(meta.read_text(encoding="utf-8"))
        for k in ("lang", "discipline", "title", "outline_confirmed"):
            if k not in m:
                reasons.append(f"meta.json 缺字段 {k}")
        if m.get("lang") not in ("zh", "en"):
            reasons.append("meta.lang 必须 zh 或 en（中英文分轨）")
        if not m.get("outline_confirmed"):
            reasons.append("大纲未经用户确认（outline_confirmed=false）")
    if not (w / "thinking-map.md").exists():
        reasons.append("缺 thinking-map.md（矛盾立项+四堆+设计必然性+验证计划）")
    if not (w / "evidence-map.md").exists() and not (Path(project) / "plan" / "evidence-map.md").exists():
        reasons.append("缺 evidence-map.md（四类证据、逐claim溯源）")
    return emit(project, "prepare", not reasons, reasons)


def draft_files(project):
    p = Path(project)
    cands = list((p / "chapters").glob("*.md")) if (p / "chapters").exists() else []
    cands += list(p.glob("0*_*/00_正文工作稿/*.md"))
    return cands


def check_write(project):
    reasons = []
    files = draft_files(project)
    if not files:
        reasons.append("无章节工作稿（chapters/*.md 或 0X_*/00_正文工作稿/*.md）")
    for f in files:
        r = subprocess.run([sys.executable, str(SKILL / "scripts" / "thesis_scan.py"), str(f), "--fail-on", "half,citeorder"],
                           capture_output=True, text=True)
        if r.returncode == 1:
            reasons.append(f"{f.name}: 硬闸未过（半角标点/引文顺序），见 thesis_scan 输出")
        r2 = subprocess.run([sys.executable, str(SKILL / "scripts" / "cite_number.py"), str(f), "--check"],
                            capture_output=True, text=True)
        if r2.returncode == 1:
            reasons.append(f"{f.name}: 引文 key/编号问题：{r2.stdout.strip()[:120]}")
    return emit(project, "write", not reasons, reasons, {"files": [str(f) for f in files]})


def check_review(project):
    reasons = []
    w = wf(project)
    if not (w / "coldread" / "manifest.json").exists():
        reasons.append("缺冷读包 .workflow/coldread/manifest.json（只含渲染图+caption）")
    if not (w / "four-pass-report.md").exists():
        reasons.append("缺 four-pass-report.md（论证结构/证据范围/学术表达/交付完整性）")
    return emit(project, "review", not reasons, reasons)


def status(project):
    w = wf(project)
    states = {}
    for s in ("prepare", "write", "review"):
        p = w / f"{s}_check.json"
        states[s] = json.loads(p.read_text(encoding="utf-8"))["state"] if p.exists() else "DRAFT_ONLY"
    overall = "PASS" if all(v == "PASS" for v in states.values()) else (
        "BLOCKED" if any(v == "BLOCKED" for v in states.values()) else "DRAFT_ONLY")
    print(json.dumps({"overall": overall, **states}, ensure_ascii=False))
    return overall


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["prepare", "write", "review", "status"])
    ap.add_argument("--project", required=True)
    a = ap.parse_args()
    if a.stage == "prepare":
        ok = check_prepare(a.project)
    elif a.stage == "write":
        ok = check_write(a.project)
    elif a.stage == "review":
        ok = check_review(a.project)
    else:
        status(a.project)
        return 0
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
