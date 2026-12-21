#!/usr/bin/env python3
"""gate.py — 阶段门禁（prepare / write / review / status），统一基于 <PROJECT>/.paper/，支持 strict / light 两档。
状态即文件，三态报告：PASS / BLOCKED / DRAFT_ONLY。检查失败修正文或补齐材料，绝不篡改检查脚本。
用法：
  python3 scripts/gate.py prepare|write|review|status --project <PROJECT> [--profile light|strict] [--submission]
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
STATES = ("PASS", "BLOCKED", "DRAFT_ONLY")
VALID_LANG = ("zh", "en")
VALID_GENRE = ("journal_conf", "thesis", "review", "proposal")
VALID_DISCIPLINE = ("stem", "medical", "law", "hss_empirical", "hss_humanities")
VALID_STYLE = ("gbt7714_numeric", "ieee_numeric", "apa7", "mla9", "chicago18", "author_year", "footnote")
NUMERIC_STYLES = {"gbt7714_numeric", "ieee_numeric"}

RE_CONTAMINATION = re.compile(
    r"(?:###\s*(?:人工复核项|跳过的高风险项|未修改但可疑项)|回填模板|讨论提示|请用户替换|this section is a template)"
)
RE_PLACEHOLDER = re.compile(r"(?:\[待真实实验替换\]|\[待(?:回填|补)[^\]]*\]|\[REF_NEEDED[^\]]*\]|\bTBD\b|\bTODO\b)")


def paper_dir(project):
    d = Path(project) / ".paper"
    d.mkdir(parents=True, exist_ok=True)
    return d


def load_meta(project, profile_override=None):
    p = paper_dir(project) / "meta.json"
    if not p.exists():
        return None
    meta = json.loads(p.read_text(encoding="utf-8"))
    if profile_override:
        meta["gate_profile"] = profile_override
    return meta


def emit(project, stage, ok, reasons, extra=None):
    rec = {"stage": stage, "state": "PASS" if ok else "BLOCKED", "reasons": reasons}
    if extra:
        rec.update(extra)
    p = paper_dir(project) / f"{stage}_check.json"
    p.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[{stage}] {rec['state']}")
    for r in reasons:
        print("  -", r)
    return ok


def check_prepare(project, profile_override=None):
    w = paper_dir(project)
    reasons = []
    meta = load_meta(project, profile_override)
    profile = profile_override or (meta.get("gate_profile", "light") if meta else "light")

    if not meta:
        reasons.append("缺 .paper/meta.json（请运行 scripts/kb_init.py 初始化）")
    else:
        for k in ("title", "lang", "genre", "discipline", "citation_style", "outline_confirmed"):
            if k not in meta or meta[k] in (None, ""):
                reasons.append(f"meta.json 缺必填字段 {k}")
        if meta.get("lang") not in VALID_LANG:
            reasons.append(f"meta.lang 无效：{meta.get('lang')}（须为 zh 或 en）")
        if meta.get("genre") not in VALID_GENRE:
            reasons.append(f"meta.genre 无效：{meta.get('genre')}（须为 {', '.join(VALID_GENRE)}）")
        if meta.get("discipline") not in VALID_DISCIPLINE:
            reasons.append(f"meta.discipline 无效：{meta.get('discipline')}（须为 {', '.join(VALID_DISCIPLINE)}）")
        if meta.get("citation_style") not in VALID_STYLE:
            reasons.append(f"meta.citation_style 无效：{meta.get('citation_style')}")
        if meta.get("gate_profile", "light") not in ("light", "strict"):
            reasons.append(f"meta.gate_profile 无效：{meta.get('gate_profile')}（须为 light 或 strict）")
        if not meta.get("outline_confirmed"):
            reasons.append("大纲未经用户确认（outline_confirmed=false）")

    # 双档位必选：4 张防遗忘核心卡中的 3 张硬必需（voice-profile 推荐）
    for req_card, desc in (
        ("core-facts.md", "L0 常驻事实与术语速查卡"),
        ("kb-index.md", "L1 按章反查知识库索引"),
        ("chapter-memory.md", "L2 滚动跨章记忆"),
    ):
        if not (w / req_card).exists():
            reasons.append(f"缺 .paper/{req_card}（{desc}）")

    # strict 档强制扩展准备件
    if profile == "strict":
        if not (w / "thinking-map.md").exists():
            reasons.append("[strict] 缺 .paper/thinking-map.md（矛盾立项与验证计划）")
        if not (w / "source-pool.md").exists() and not (w / "evidence-map.md").exists():
            reasons.append("[strict] 缺 .paper/source-pool.md（或 evidence-map.md）")

    extra = {
        "profile": profile,
        "voice_profile_present": (w / "voice-profile.md").exists(),
    }
    return emit(project, "prepare", not reasons, reasons, extra)


def discover_drafts(project, meta):
    root = Path(project)
    patterns = (meta or {}).get("draft_paths") or ["chapters/*.md"]
    found = []
    seen = set()
    for pat in patterns:
        for p in sorted(root.glob(pat)):
            if p.is_file() and ".paper" not in p.parts:
                rp = p.resolve()
                if rp not in seen:
                    seen.add(rp)
                    found.append(p)
    return found


def check_write(project, profile_override=None, submission=False):
    w = paper_dir(project)
    meta = load_meta(project, profile_override)
    reasons = []
    if not meta:
        reasons.append("缺 .paper/meta.json，无法确定语种、引用体例与门禁档位")
        return emit(project, "write", False, reasons)

    profile = meta.get("gate_profile", "light")
    lang = meta.get("lang", "zh")
    cstyle = meta.get("citation_style", "gbt7714_numeric" if lang == "zh" else "ieee_numeric")
    files = discover_drafts(project, meta)

    if not files:
        reasons.append(f"未找到章节工作稿（检查 meta.json draft_paths={meta.get('draft_paths', ['chapters/*.md'])}）")

    if profile == "strict":
        tp_dir = w / "task-packets"
        bp_dir = w / "blueprints"
        if not tp_dir.exists() or not list(tp_dir.glob("*.md")):
            reasons.append("[strict] 缺任务包目录或文件（.paper/task-packets/*.md）")
        if not bp_dir.exists() or not list(bp_dir.glob("*.md")):
            reasons.append("[strict] 缺段落蓝图目录或文件（.paper/blueprints/*.md）")

    refs_json = w / "refs.json"
    for f in files:
        text = f.read_text(encoding="utf-8")
        if RE_CONTAMINATION.search(text):
            reasons.append(f"{f.name}: 检测到正文污染（含审计报告栏或过程模板提示）")
        if submission and RE_PLACEHOLDER.search(text):
            reasons.append(f"{f.name}: 提交模式下存在未清理占位符")

        cmd = [
            sys.executable,
            str(SKILL / "scripts" / "thesis_scan.py"),
            str(f),
            "--lang", lang,
            "--citation-style", cstyle,
            "--profile", profile,
        ]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            hard_lines = [ln.strip() for ln in r.stdout.splitlines() if "·硬闸]" in ln][:3]
            detail = "；".join(hard_lines) if hard_lines else r.stdout.strip()[:140]
            reasons.append(f"{f.name}: thesis_scan({profile}/{lang}/{cstyle}) 硬闸未过：{detail}")

        if cstyle in NUMERIC_STYLES:
            cmd2 = [sys.executable, str(SKILL / "scripts" / "cite_number.py"), str(f), "--check"]
            if refs_json.exists():
                cmd2 += ["--refs", str(refs_json)]
            r2 = subprocess.run(cmd2, capture_output=True, text=True)
            if r2.returncode != 0:
                reasons.append(f"{f.name}: cite_number 校验失败：{r2.stdout.strip()[:140]}")

    return emit(
        project,
        "write",
        not reasons,
        reasons,
        {"profile": profile, "lang": lang, "citation_style": cstyle, "files": [str(f) for f in files]},
    )


def check_review(project, profile_override=None, submission=False):
    w = paper_dir(project)
    meta = load_meta(project, profile_override)
    reasons = []
    if not meta:
        reasons.append("缺 .paper/meta.json")
        return emit(project, "review", False, reasons)

    profile = meta.get("gate_profile", "light")
    write_rec = w / "write_check.json"
    if not write_rec.exists():
        reasons.append("尚未执行 write 门禁（缺 .paper/write_check.json）")
    else:
        wstate = json.loads(write_rec.read_text(encoding="utf-8")).get("state")
        if wstate != "PASS":
            reasons.append(f"write 门禁当前状态为 {wstate}，须先通过 write 门禁")

    if submission:
        for f in discover_drafts(project, meta):
            if RE_PLACEHOLDER.search(f.read_text(encoding="utf-8")):
                reasons.append(f"{f.name}: submission 模式下禁止残留未回填占位符")

    if profile == "strict":
        if not (w / "four-pass-report.md").exists():
            reasons.append("[strict] 缺 .paper/four-pass-report.md（四遍整稿审报告）")
        if not meta.get("no_figures", False) and not (w / "coldread" / "manifest.json").exists():
            reasons.append("[strict] 缺冷读包 .paper/coldread/manifest.json（纯文本无图论文可在 meta.json 设 no_figures=true）")
        prog = w / "progress.md"
        if not prog.exists():
            reasons.append("[strict] 缺 .paper/progress.md（需含 Capability-use audit 记录）")
        else:
            ptxt = prog.read_text(encoding="utf-8")
            m_aud = re.search(r"(?im)^###\s*capability-use audit\b(.*)$", ptxt, re.S)
            if not m_aud:
                reasons.append("[strict] .paper/progress.md 缺 '### Capability-use audit' 实填小节")
            else:
                # 截取到下一个 ##/### 标题之前，确认非空白且非“待记录”占位
                tail = m_aud.group(1)
                next_h = re.search(r"\n#{2,3}\s+", tail)
                body = tail[: next_h.start()] if next_h else tail
                non_empty = [ln.strip() for ln in body.splitlines() if ln.strip() and not ln.strip().startswith("<!--")]
                if not non_empty or all("待记录" in ln for ln in non_empty):
                    reasons.append("[strict] .paper/progress.md 中 Capability-use audit 尚未实填")

    extra = {
        "profile": profile,
        "deai_audit_present": (w / "deai-audit.md").exists(),
        "coldread_present": (w / "coldread" / "manifest.json").exists(),
    }
    return emit(project, "review", not reasons, reasons, extra)


def status(project, profile_override=None):
    w = paper_dir(project)
    meta = load_meta(project, profile_override) or {}
    states = {}
    for s in ("prepare", "write", "review"):
        p = w / f"{s}_check.json"
        states[s] = json.loads(p.read_text(encoding="utf-8"))["state"] if p.exists() else "DRAFT_ONLY"
    overall = (
        "PASS"
        if all(v == "PASS" for v in states.values())
        else ("BLOCKED" if any(v == "BLOCKED" for v in states.values()) else "DRAFT_ONLY")
    )
    out = {
        "overall": overall,
        "profile": meta.get("gate_profile", "light"),
        "lang": meta.get("lang"),
        "genre": meta.get("genre"),
        "discipline": meta.get("discipline"),
        "output_target": meta.get("output_target", "markdown"),
        **states,
    }
    print(json.dumps(out, ensure_ascii=False))
    return overall


def main():
    ap = argparse.ArgumentParser(description="Stage gate controller for research-writing-skill.")
    ap.add_argument("stage", choices=["prepare", "write", "review", "status"])
    ap.add_argument("--project", required=True)
    ap.add_argument("--profile", choices=["light", "strict"], default=None)
    ap.add_argument("--submission", action="store_true")
    a = ap.parse_args()
    if a.stage == "prepare":
        ok = check_prepare(a.project, a.profile)
    elif a.stage == "write":
        ok = check_write(a.project, a.profile, a.submission)
    elif a.stage == "review":
        ok = check_review(a.project, a.profile, a.submission)
    else:
        status(a.project, a.profile)
        return 0
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
