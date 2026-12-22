#!/usr/bin/env python3
"""rw.py — 科研写作技能统一无依赖 Python CLI（跨 macOS / Linux / Windows / 沙箱）。
统一入口替代 Makefile 与零散壳脚本，覆盖初始化、全库覆盖率审计、资料解析、一键阶段验证、
引文编号与顺序核查、保护跨度快照比对、文献验真、冷读包与状态看板。

用法：
  python3 scripts/rw.py init <PROJECT> [--lang zh|en] [--genre ...] [--discipline ...] [--profile light|strict]
  python3 scripts/rw.py audit-kb <PROJECT> [--json]
  python3 scripts/rw.py digest <FILE> [--out OUT.txt] [--max-chars 40000]
  python3 scripts/rw.py check <PROJECT> [--stage prepare|write|review|all] [--profile light|strict] [--submission] [--json]
  python3 scripts/rw.py cite <FILE...> [--refs ...] [--style gbt7714|ieee] [--out ...] [--bib ...] [--check]
  python3 scripts/rw.py snapshot <FILE> [--project <PROJECT>]
  python3 scripts/rw.py diff <FILE> [--old <OLD>] [--lock <LOCK>] [--allow]
  python3 scripts/rw.py status <PROJECT> [--profile light|strict] [--json]
  python3 scripts/rw.py verify-refs [ARGS...]
  python3 scripts/rw.py coldread [ARGS...]
  python3 scripts/rw.py test
"""
import argparse
import datetime
import json
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPTS_DIR.parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import cite_number
import kb_init
import protected_diff
import thesis_scan

VALID_LANG = ("zh", "en")
VALID_GENRE = ("journal_conf", "thesis", "review", "proposal")
VALID_DISCIPLINE = ("stem", "medical", "law", "hss_empirical", "hss_humanities")
VALID_STYLE = ("gbt7714_numeric", "ieee_numeric", "apa7", "mla9", "chicago18", "author_year", "footnote")
NUMERIC_STYLES = {"gbt7714_numeric", "ieee_numeric"}

RE_CONTAMINATION = re.compile(
    r"(?:###\s*(?:人工复核项|跳过的高风险项|未修改但可疑项)|回填模板|讨论提示|请用户替换|this section is a template)"
)
RE_PLACEHOLDER = re.compile(r"(?:\[待真实实验替换\]|\[待(?:回填|补)[^\]]*\]|\[REF_NEEDED[^\]]*\]|\bTBD\b|\bTODO\b)")


def _now_iso():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()


def paper_dir(project):
    d = Path(project).resolve() / ".paper"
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


def load_state(project):
    p = paper_dir(project) / "state.json"
    if p.exists():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            pass
    return {"stages": {}, "chapters": {}, "overall": "DRAFT_ONLY"}


def save_state(project, state):
    state["updated_at"] = _now_iso()
    stages = state.get("stages", {})
    vals = [stages.get(s, {}).get("state", "DRAFT_ONLY") for s in ("prepare", "write", "review")]
    if all(v == "PASS" for v in vals):
        state["overall"] = "PASS"
    elif any(v == "BLOCKED" for v in vals):
        state["overall"] = "BLOCKED"
    else:
        state["overall"] = "DRAFT_ONLY"
    p = paper_dir(project) / "state.json"
    p.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return state


def discover_drafts(project, meta):
    root = Path(project).resolve()
    patterns = (meta or {}).get("draft_paths") or ["chapters/*.md"]
    found, seen = [], set()
    for pat in patterns:
        for p in sorted(root.glob(pat)):
            if p.is_file() and ".paper" not in p.parts:
                rp = p.resolve()
                if rp not in seen:
                    seen.add(rp)
                    found.append(p)
    return found


def find_project_root(file_path, explicit_project=None):
    if explicit_project:
        return Path(explicit_project).resolve()
    p = Path(file_path).resolve()
    for anc in (p.parent, *p.parents[:5]):
        if (anc / ".paper" / "meta.json").exists() or (anc / ".paper").is_dir():
            return anc
    return Path.cwd().resolve()


def _safe_stem(file_path: Path, project: Path):
    try:
        rel = file_path.resolve().relative_to(project.resolve()).as_posix()
    except ValueError:
        rel = file_path.name
    return re.sub(r"[^A-Za-z0-9_\u4e00-\u9fff\-]+", "_", rel).strip("_")


def create_snapshot(file_path, project_dir=None, keep=5):
    f = Path(file_path).resolve()
    if not f.is_file():
        raise FileNotFoundError(f"文件不存在：{f}")
    proj = find_project_root(f, project_dir)
    snap_dir = paper_dir(proj) / "snapshots"
    snap_dir.mkdir(parents=True, exist_ok=True)
    stem = _safe_stem(f, proj)
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    dst = snap_dir / f"{stem}__{ts}{f.suffix or '.md'}"
    shutil.copyfile(f, dst)
    # 滚动保留最近 keep 份快照，防止磁盘膨胀
    existing = sorted(snap_dir.glob(f"{stem}__*{f.suffix or '.md'}"))
    for old in existing[:-keep]:
        try:
            old.unlink()
        except OSError:
            pass
    return dst


def latest_snapshot(file_path, project_dir=None):
    f = Path(file_path).resolve()
    proj = find_project_root(f, project_dir)
    snap_dir = paper_dir(proj) / "snapshots"
    if not snap_dir.exists():
        return None
    stem = _safe_stem(f, proj)
    existing = sorted(snap_dir.glob(f"{stem}__*{f.suffix or '.md'}"))
    return existing[-1] if existing else None


def digest_file(file_path, max_chars=40000):
    """零依赖解析 .docx（段落+表格）与多后端降级解析 .pdf / 文本文件，便于本地知识库资料读取。"""
    p = Path(file_path).resolve()
    if not p.is_file():
        raise FileNotFoundError(f"文件不存在：{p}")
    ext = p.suffix.lower()

    if ext == ".docx":
        with zipfile.ZipFile(p, "r") as zf:
            xml_bytes = zf.read("word/document.xml")
        root = ET.fromstring(xml_bytes)
        ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        chunks = []
        body = root.find("w:body", ns)
        if body is not None:
            for child in body:
                tag = child.tag.rsplit("}", 1)[-1]
                if tag == "p":
                    txt = "".join(t.text or "" for t in child.findall(".//w:t", ns)).strip()
                    if txt:
                        chunks.append(txt)
                elif tag == "tbl":
                    for tr in child.findall(".//w:tr", ns):
                        cells = []
                        for tc in tr.findall(".//w:tc", ns):
                            ct = "".join(t.text or "" for t in tc.findall(".//w:t", ns)).strip()
                            cells.append(ct.replace("\n", " "))
                        if any(cells):
                            chunks.append("| " + " | ".join(cells) + " |")
        text = "\n\n".join(chunks)
        backend = "stdlib-docx-xml"
    elif ext == ".pdf":
        text = None
        backend = None
        # 1. PyMuPDF (fitz)
        try:
            import fitz  # type: ignore
            doc = fitz.open(str(p))
            text = "\n\n".join(page.get_text("text") for page in doc)
            doc.close()
            backend = "pymupdf"
        except Exception:
            pass
        # 2. pypdf / PyPDF2
        if text is None:
            for mod_name in ("pypdf", "PyPDF2"):
                try:
                    mod = __import__(mod_name)
                    reader = mod.PdfReader(str(p))
                    text = "\n\n".join((pg.extract_text() or "") for pg in reader.pages)
                    backend = mod_name
                    break
                except Exception:
                    pass
        # 3. pdfplumber
        if text is None:
            try:
                import pdfplumber  # type: ignore
                with pdfplumber.open(str(p)) as pdf:
                    text = "\n\n".join((pg.extract_text() or "") for pg in pdf.pages)
                backend = "pdfplumber"
            except Exception:
                pass
        # 4. pdftotext CLI
        if text is None and shutil.which("pdftotext"):
            r = subprocess.run(["pdftotext", str(p), "-"], capture_output=True, text=True)
            if r.returncode == 0 and r.stdout.strip():
                text = r.stdout
                backend = "pdftotext"
        # 5. macOS 原生 PDFKit（零额外依赖）
        if text is None and sys.platform == "darwin" and shutil.which("swift"):
            swift_code = (
                "import Foundation; import PDFKit; "
                "let u = URL(fileURLWithPath: CommandLine.arguments[1]); "
                "if let d = PDFDocument(url: u) { "
                "for i in 0..<d.pageCount { if let s = d.page(at: i)?.string { print(s) } } }"
            )
            r = subprocess.run(["swift", "-e", swift_code, str(p)], capture_output=True, text=True, timeout=30)
            if r.returncode == 0 and r.stdout.strip():
                text = r.stdout
                backend = "macos-pdfkit"
        if text is None:
            raise RuntimeError(
                "当前环境未安装 PDF 解析后端（尝试过 pymupdf/pypdf/pdfplumber/pdftotext）。"
                "可安装任一工具（如 `pip install pypdf` 或 `brew install poppler`）后重试。"
            )
    else:
        text = p.read_text(encoding="utf-8", errors="ignore")
        backend = "utf8-text"

    truncated = False
    if max_chars and len(text) > max_chars:
        text = text[:max_chars]
        truncated = True
    return {"file": str(p), "backend": backend, "chars": len(text), "truncated": truncated, "text": text}


def _check_prepare(project, profile_override=None):
    w = paper_dir(project)
    reasons, warnings = [], []
    meta = load_meta(project, profile_override)
    profile = profile_override or (meta.get("gate_profile", "light") if meta else "light")

    if not meta:
        reasons.append("缺 .paper/meta.json（请先运行 `python3 scripts/rw.py init <PROJECT>`）")
    else:
        for k in ("title", "lang", "genre", "discipline", "citation_style"):
            if k not in meta or meta[k] in (None, ""):
                reasons.append(f"meta.json 缺必填字段 {k}")
        if meta.get("lang") not in VALID_LANG:
            reasons.append(f"meta.lang 无效：{meta.get('lang')}（须为 zh 或 en）")
        if meta.get("genre") not in VALID_GENRE:
            reasons.append(f"meta.genre 无效：{meta.get('genre')}")
        if meta.get("discipline") not in VALID_DISCIPLINE:
            reasons.append(f"meta.discipline 无效：{meta.get('discipline')}")
        if meta.get("citation_style") not in VALID_STYLE:
            reasons.append(f"meta.citation_style 无效：{meta.get('citation_style')}")
        if meta.get("gate_profile", "light") not in ("light", "strict"):
            reasons.append(f"meta.gate_profile 无效：{meta.get('gate_profile')}")
        if not meta.get("outline_confirmed"):
            reasons.append("大纲未经用户确认（meta.json 中 outline_confirmed=false）")

    for req_card, desc in (
        ("core-facts.md", "L0 常驻真值卡"),
        ("kb-index.md", "L1 知识库索引"),
        ("chapter-memory.md", "L2 滚动跨章记忆"),
    ):
        if not (w / req_card).exists():
            reasons.append(f"缺 .paper/{req_card}（{desc}）")

    if profile == "strict":
        if not (w / "source-pool.md").exists() and not (w / "evidence-map.md").exists():
            reasons.append("[strict] 缺 .paper/source-pool.md（文献与证据池）")

    kb_rep = kb_init.audit_kb(project)
    warnings.extend(kb_rep.get("warnings", []))

    return {
        "stage": "prepare",
        "state": "PASS" if not reasons else "BLOCKED",
        "profile": profile,
        "reasons": reasons,
        "warnings": warnings,
        "voice_profile_present": (w / "voice-profile.md").exists(),
        "kb_coverage_pct": kb_rep.get("coverage_pct", 100.0),
        "unindexed_high_signal_count": kb_rep.get("unindexed_high_signal_count", 0),
    }


def _check_write(project, profile_override=None, submission=False):
    w = paper_dir(project)
    meta = load_meta(project, profile_override)
    reasons, warnings = [], []
    if not meta:
        return {
            "stage": "write",
            "state": "BLOCKED",
            "reasons": ["缺 .paper/meta.json，无法确定语种、引用体例与门禁档位"],
            "warnings": [],
            "files": [],
        }

    profile = meta.get("gate_profile", "light")
    lang = meta.get("lang", "zh")
    cstyle = meta.get("citation_style", "gbt7714_numeric" if lang == "zh" else "ieee_numeric")
    files = discover_drafts(project, meta)

    if not files:
        reasons.append(f"未找到章节工作稿（检查 meta.json draft_paths={meta.get('draft_paths', ['chapters/*.md'])}）")

    fail_set = thesis_scan.resolve_fail_set(profile, lang, None)
    per_file_scan = thesis_scan.scan_many(files, lang=lang, citation_style=cstyle) if files else {}

    per_file_ok = {}
    for f in files:
        fp = str(f)
        file_fails = []
        text = f.read_text(encoding="utf-8")
        if RE_CONTAMINATION.search(text):
            msg = f"{f.name}: 检测到正文污染（含审计报告栏或过程模板提示）"
            reasons.append(msg)
            file_fails.append(msg)
        if submission and RE_PLACEHOLDER.search(text):
            msg = f"{f.name}: 提交模式下存在未清理占位符"
            reasons.append(msg)
            file_fails.append(msg)

        hits = per_file_scan.get(fp, [])
        hard_items, adv_counts = [], Counter()
        for idx, h, _ in hits:
            for k, vals in h.items():
                if k in fail_set:
                    hard_items.append(f"[{thesis_scan.CN.get(k, k)}·硬闸] L{idx}: {' | '.join(vals)}")
                else:
                    adv_counts[k] += len(vals)
        if hard_items:
            msg = f"{f.name}: thesis_scan({profile}/{lang}/{cstyle}) 硬闸未过：{'；'.join(hard_items[:3])}"
            reasons.append(msg)
            file_fails.append(msg)
        if adv_counts:
            adv_str = "，".join(f"{thesis_scan.CN.get(k, k)}×{v}" for k, v in adv_counts.items())
            warnings.append(f"{f.name}: 审校提示（{adv_str}）")
        per_file_ok[fp] = not file_fails

    refs_json = w / "refs.json"
    cite_summary = {}
    if files and (cstyle in NUMERIC_STYLES or refs_json.exists()):
        refs = cite_number.load_refs(refs_json)
        cite_probs, cite_info = cite_number.check_files(files, refs)
        cite_summary = cite_info
        if cite_probs:
            reasons.append(f"cite_number 校验失败：{'；'.join(cite_probs[:4])}")
            for fp in per_file_ok:
                if any(Path(fp).name in pr for pr in cite_probs) or len(files) == 1:
                    per_file_ok[fp] = False

    return {
        "stage": "write",
        "state": "PASS" if not reasons else "BLOCKED",
        "profile": profile,
        "lang": lang,
        "citation_style": cstyle,
        "reasons": reasons,
        "warnings": warnings,
        "files": [str(f) for f in files],
        "per_file_ok": per_file_ok,
        "citations": cite_summary,
    }


def _check_review(project, write_res=None, profile_override=None, submission=False):
    w = paper_dir(project)
    meta = load_meta(project, profile_override)
    reasons, warnings = [], []
    if not meta:
        return {"stage": "review", "state": "BLOCKED", "reasons": ["缺 .paper/meta.json"], "warnings": []}

    profile = meta.get("gate_profile", "light")
    if write_res is None:
        st = load_state(project)
        write_res = st.get("stages", {}).get("write")
    if not write_res:
        reasons.append("尚未执行 write 检查（请运行 `python3 scripts/rw.py check <PROJECT>`）")
    elif write_res.get("state") != "PASS":
        reasons.append(f"write 检查当前状态为 {write_res.get('state')}，须先通过 write 检查")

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
                tail = m_aud.group(1)
                next_h = re.search(r"\n#{2,3}\s+", tail)
                body = tail[: next_h.start()] if next_h else tail
                non_empty = [ln.strip() for ln in body.splitlines() if ln.strip() and not ln.strip().startswith("<!--")]
                if not non_empty or all("待记录" in ln for ln in non_empty):
                    reasons.append("[strict] .paper/progress.md 中 Capability-use audit 尚未实填")

    return {
        "stage": "review",
        "state": "PASS" if not reasons else "BLOCKED",
        "profile": profile,
        "reasons": reasons,
        "warnings": warnings,
        "deai_audit_present": (w / "deai-audit.md").exists(),
        "coldread_present": (w / "coldread" / "manifest.json").exists(),
    }


def _sync_chapters(project, state, write_res=None):
    proj = Path(project).resolve()
    meta = load_meta(proj) or {}
    chapters = state.setdefault("chapters", {})
    per_file_ok = (write_res or {}).get("per_file_ok", {})

    for f in discover_drafts(proj, meta):
        rel = f.resolve().relative_to(proj).as_posix()
        rec = chapters.setdefault(rel, {"stage": "planned"})
        if str(f) in per_file_ok:
            rec["stage"] = "verified" if per_file_ok[str(f)] else "drafted"
        elif f.stat().st_size > 0 and rec.get("stage") == "planned":
            rec["stage"] = "drafted"


def run_check(project, stage="all", profile_override=None, submission=False):
    state = load_state(project)
    out = {}
    if stage in ("prepare", "all"):
        res_p = _check_prepare(project, profile_override)
        state["stages"]["prepare"] = res_p
        out["prepare"] = res_p
    write_res = None
    if stage in ("write", "all"):
        write_res = _check_write(project, profile_override, submission)
        state["stages"]["write"] = write_res
        out["write"] = write_res
        _sync_chapters(project, state, write_res)
    if stage in ("review", "all"):
        res_r = _check_review(project, write_res=write_res, profile_override=profile_override, submission=submission)
        state["stages"]["review"] = res_r
        out["review"] = res_r

    state = save_state(project, state)
    ok = all(v["state"] == "PASS" for v in out.values())
    return ok, out, state


def get_status(project, profile_override=None):
    meta = load_meta(project, profile_override) or {}
    state = load_state(project)
    stages = state.get("stages", {})
    return {
        "overall": state.get("overall", "DRAFT_ONLY"),
        "profile": meta.get("gate_profile", "light"),
        "lang": meta.get("lang"),
        "genre": meta.get("genre"),
        "discipline": meta.get("discipline"),
        "output_target": meta.get("output_target", "markdown"),
        "prepare": stages.get("prepare", {}).get("state", "DRAFT_ONLY"),
        "write": stages.get("write", {}).get("state", "DRAFT_ONLY"),
        "review": stages.get("review", {}).get("state", "DRAFT_ONLY"),
        "chapters": state.get("chapters", {}),
    }


def _print_check_human(results, state):
    for st_name, rec in results.items():
        print(f"[{st_name}] {rec['state']}")
        for r in rec.get("reasons", []):
            print("  - [阻断]", r)
        for w in rec.get("warnings", []):
            print("  - [提示]", w)
    print(f"[overall] {state['overall']}")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="rw.py", description="Unified stdlib CLI for research-writing-skill.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    # init
    p_init = sub.add_parser("init", help="Initialize <PROJECT>/.paper/ and full 4-bucket KB index.")
    p_init.add_argument("project", nargs="?", default=".")
    p_init.add_argument("--lang", default="zh", choices=["zh", "en"])
    p_init.add_argument("--genre", default="journal_conf", choices=["journal_conf", "thesis", "review", "proposal"])
    p_init.add_argument("--discipline", default="stem", choices=["stem", "medical", "law", "hss_empirical", "hss_humanities"])
    p_init.add_argument("--profile", default="light", choices=["light", "strict"])
    p_init.add_argument("--output-target", default="markdown", choices=["markdown", "docx", "latex"])
    p_init.add_argument("--title", default=None)
    p_init.add_argument("--force", action="store_true")

    # audit-kb
    p_akb = sub.add_parser("audit-kb", help="Run full-workspace KB coverage audit (no truncation).")
    p_akb.add_argument("project", nargs="?", default=".")
    p_akb.add_argument("--json", action="store_true")

    # digest
    p_dig = sub.add_parser("digest", help="Extract text from local .docx (stdlib) or .pdf/.md files.")
    p_dig.add_argument("file")
    p_dig.add_argument("--out", default=None)
    p_dig.add_argument("--max-chars", type=int, default=40000)

    # check
    p_chk = sub.add_parser("check", help="Run unified gate check (prepare / write / review / all).")
    p_chk.add_argument("project", nargs="?", default=".")
    p_chk.add_argument("--stage", default="all", choices=["prepare", "write", "review", "all"])
    p_chk.add_argument("--profile", default=None, choices=["light", "strict"])
    p_chk.add_argument("--submission", action="store_true")
    p_chk.add_argument("--json", action="store_true")

    # cite
    p_cite = sub.add_parser("cite", help="Check or freeze [@key] citations (GB/T 7714 & IEEE).")
    p_cite.add_argument("files", nargs="+")
    p_cite.add_argument("--refs", default=None)
    p_cite.add_argument("--style", default="gbt7714", choices=["gbt7714", "ieee"])
    p_cite.add_argument("--out", default=None)
    p_cite.add_argument("--bib", default=None)
    p_cite.add_argument("--check", action="store_true")

    # snapshot
    p_snap = sub.add_parser("snapshot", help="Save rolling pre-edit snapshot (keeps last 5) under .paper/snapshots/.")
    p_snap.add_argument("file")
    p_snap.add_argument("--project", default=None)

    # diff
    p_diff = sub.add_parser("diff", help="Run protected_diff against --old or latest snapshot.")
    p_diff.add_argument("file")
    p_diff.add_argument("--old", default=None)
    p_diff.add_argument("--project", default=None)
    p_diff.add_argument("--lock", default=None)
    p_diff.add_argument("--allow", action="store_true")

    # status
    p_st = sub.add_parser("status", help="Show live project status from .paper/state.json & meta.json.")
    p_st.add_argument("project", nargs="?", default=".")
    p_st.add_argument("--profile", default=None, choices=["light", "strict"])
    p_st.add_argument("--json", action="store_true")

    # passthrough wrappers
    p_vr = sub.add_parser("verify-refs", help="Delegate to verify_literature.py.")
    p_vr.add_argument("extra", nargs=argparse.REMAINDER)
    p_cr = sub.add_parser("coldread", help="Delegate to coldread_packet.py.")
    p_cr.add_argument("extra", nargs=argparse.REMAINDER)
    sub.add_parser("test", help="Run repository integrity check and full unittest suite.")

    a = ap.parse_args(argv)

    if a.cmd == "init":
        res = kb_init.init_project(
            a.project, lang=a.lang, genre=a.genre, discipline=a.discipline,
            profile=a.profile, output_target=a.output_target, title=a.title, force=a.force,
        )
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0

    if a.cmd == "audit-kb":
        res = kb_init.audit_kb(a.project)
        if a.json:
            print(json.dumps(res, ensure_ascii=False, indent=2))
        else:
            print(
                f"KB Audit: total={res['total_files']} | high_signal={res['high_signal_total']} "
                f"| indexed={res['indexed_high_signal']} ({res['coverage_pct']}%) "
                f"| bulk_dirs={len(res['bulk_grouped_dirs'])}"
            )
            for w in res["warnings"]:
                print("  - [提示]", w)
            if res["unindexed_high_signal"]:
                print("  未入索引高信号文件样例（前15条）：")
                for item in res["unindexed_high_signal"][:15]:
                    print(f"    * [{item['bucket']}/{item['tier']}] {item['path']}")
        return 0

    if a.cmd == "digest":
        try:
            res = digest_file(a.file, max_chars=a.max_chars)
        except Exception as exc:
            print(f"[ERROR] {exc}", file=sys.stderr)
            return 1
        if a.out:
            Path(a.out).write_text(res["text"], encoding="utf-8")
            print(json.dumps({k: v for k, v in res.items() if k != "text"}, ensure_ascii=False))
        else:
            print(f"# Digest ({res['backend']}, {res['chars']} chars, truncated={res['truncated']})\n")
            print(res["text"])
        return 0

    if a.cmd == "check":
        ok, results, state = run_check(a.project, stage=a.stage, profile_override=a.profile, submission=a.submission)
        if a.json:
            print(json.dumps({"overall": state["overall"], "results": results, "chapters": state.get("chapters", {})}, ensure_ascii=False, indent=2))
        else:
            _print_check_human(results, state)
        return 0 if ok else 1

    if a.cmd == "cite":
        argv_c = list(a.files)
        if a.refs:
            argv_c += ["--refs", a.refs]
        argv_c += ["--style", a.style]
        if a.out:
            argv_c += ["--out", a.out]
        if a.bib:
            argv_c += ["--bib", a.bib]
        if a.check:
            argv_c += ["--check"]
        r = subprocess.run([sys.executable, str(SCRIPTS_DIR / "cite_number.py"), *argv_c])
        return r.returncode

    if a.cmd == "snapshot":
        dst = create_snapshot(a.file, a.project)
        print(json.dumps({"snapshot": str(dst)}, ensure_ascii=False))
        return 0

    if a.cmd == "diff":
        old_p = Path(a.old) if a.old else latest_snapshot(a.file, a.project)
        if not old_p or not old_p.exists():
            print("[ERROR] 未提供 --old 且 .paper/snapshots/ 中无该文件历史快照", file=sys.stderr)
            return 2
        proj = find_project_root(a.file, a.project)
        lock_p = Path(a.lock) if a.lock else (paper_dir(proj) / "lock-terms.txt")
        terms = protected_diff.load_lock_terms(lock_p) if lock_p.exists() else []
        missing, added = protected_diff.diff_texts(
            old_p.read_text(encoding="utf-8"),
            Path(a.file).read_text(encoding="utf-8"),
            terms,
        )
        if missing or added:
            print(f"保护跨度变更（对比 {old_p.name}）:")
            for k, v in missing.items():
                print(f"  丢失 {k} x{v}")
            for k, v in added.items():
                print(f"  新增 {k} x{v}")
            if not a.allow:
                return 1
            print("(--allow 已授权)")
        else:
            print(f"protected spans identical (vs {old_p.name})")
        return 0

    if a.cmd == "status":
        st = get_status(a.project, a.profile)
        print(json.dumps(st, ensure_ascii=False, indent=2 if not a.json else None))
        return 0

    if a.cmd == "verify-refs":
        return subprocess.run([sys.executable, str(SCRIPTS_DIR / "verify_literature.py"), *a.extra]).returncode

    if a.cmd == "coldread":
        return subprocess.run([sys.executable, str(SCRIPTS_DIR / "coldread_packet.py"), *a.extra]).returncode

    if a.cmd == "test":
        r1 = subprocess.run([sys.executable, str(SCRIPTS_DIR / "check_integrity.py")])
        if r1.returncode != 0:
            return r1.returncode
        return subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", str(SKILL_ROOT / "tests"), "-v"]).returncode

    return 0


if __name__ == "__main__":
    sys.exit(main())
