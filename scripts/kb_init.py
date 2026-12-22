#!/usr/bin/env python3
"""kb_init.py — 论文项目全量扫描、四桶知识库覆盖审计与 <PROJECT>/.paper/ 初始化（纯标准库）。
用法：
  python3 scripts/kb_init.py /path/to/project [--lang zh|en] [--genre thesis] [--discipline stem] [--profile light|strict]
  python3 scripts/kb_init.py /path/to/project --audit
"""
import argparse
import fnmatch
import json
import os
import re
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
TPL_DIR = SKILL / "templates" / "project-init"

IGNORE_DIRS = {
    ".git", ".paper", ".workflow", "node_modules", "__pycache__",
    ".venv", "venv", ".pytest_cache", "build", "dist", ".mypy_cache", ".ruff_cache",
}
IGNORE_FILES = {".DS_Store", "Thumbs.db", "desktop.ini"}
IGNORE_EXTS = {
    ".aux", ".bbl", ".blg", ".fls", ".fdb_latexmk", ".log", ".out",
    ".toc", ".lof", ".lot", ".synctex", ".pyc", ".pyo",
}

HIGH_SIGNAL_EXTS = {".md", ".docx", ".doc", ".pdf", ".tex", ".bib", ".ris", ".enw", ".xlsx", ".xls"}
BULK_DATA_EXTS = {
    ".png", ".jpg", ".jpeg", ".svg", ".eps", ".tif", ".tiff",
    ".csv", ".tsv", ".npy", ".npz", ".pt", ".pth", ".ckpt", ".parquet", ".json",
}
BULK_GROUP_THRESHOLD = 15

DEFAULT_CSTYLE = {
    ("zh", "stem"): "gbt7714_numeric",
    ("zh", "medical"): "gbt7714_numeric",
    ("zh", "law"): "footnote",
    ("zh", "hss_empirical"): "author_year",
    ("zh", "hss_humanities"): "footnote",
    ("en", "stem"): "ieee_numeric",
    ("en", "medical"): "ieee_numeric",
    ("en", "law"): "chicago18",
    ("en", "hss_empirical"): "apa7",
    ("en", "hss_humanities"): "chicago18",
}

DEFAULT_TARGET_CHARS = {
    "journal_conf": 8000,
    "thesis": 30000,
    "review": 10000,
    "proposal": 6000,
}

T0_HINTS = re.compile(
    r"(mock_|synthetic_|placeholder|simulated|unverified_draft|废弃|作废|deprecated|old_|_old|backup|bak|tmp|temp)",
    re.I,
)
T1_HINTS = re.compile(r"(复核|final|verified|实测|eval|metric|result|table|summary|定稿|核对|核验|统一)", re.I)

BUCKET_ORDER = {
    "实验数据与源码": 0,
    "文献库": 1,
    "历史手稿与经验": 2,
    "模板与格式规范": 3,
    "其他资料": 4,
    "废弃/占位候选": 5,
}


def load_kb_ignore(project: Path):
    p = project / ".paper" / "kb-ignore.txt"
    patterns = []
    if p.exists():
        for raw in p.read_text(encoding="utf-8").splitlines():
            s = raw.strip()
            if s and not s.startswith("#"):
                patterns.append(s)
    return patterns


def is_ignored(rel_posix: str, fname: str, ignore_patterns):
    if fname in IGNORE_FILES or fname.startswith("~$") or fname.startswith("."):
        return True
    lower = fname.lower()
    if lower.endswith(".synctex.gz") or Path(lower).suffix in IGNORE_EXTS:
        return True
    for pat in ignore_patterns:
        if fnmatch.fnmatch(rel_posix, pat) or rel_posix.startswith(pat.rstrip("/") + "/"):
            return True
    return False


def classify_file(rel_path: Path):
    s = rel_path.as_posix()
    ext = rel_path.suffix.lower()
    if T0_HINTS.search(s):
        return "废弃/占位候选", "T0"
    if ext in {".csv", ".tsv", ".xlsx", ".xls", ".json", ".py", ".r", ".m", ".ipynb", ".npz", ".parquet"}:
        tier = "T1" if (ext in {".csv", ".tsv", ".xlsx", ".json"} or T1_HINTS.search(s)) else "T2"
        return "实验数据与源码", tier
    if ext in {".bib", ".ris", ".enw"} or (re.search(r"(文献|ref|literature|paper|综述|bib|pdf)", s, re.I) and ext in {".pdf", ".md", ".txt"}):
        return "文献库", "T2"
    if re.search(r"(模板|模版|template|格式|规范|\.cls|\.bst|\.sty)", s, re.I) or ext in {".cls", ".bst", ".sty", ".dotx"}:
        return "模板与格式规范", "T2"
    if ext in {".docx", ".doc", ".tex", ".md", ".txt", ".pptx", ".ppt"}:
        tier = "T1" if T1_HINTS.search(s) else "T2"
        return "历史手稿与经验", tier
    if ext in {".png", ".jpg", ".jpeg", ".svg", ".eps", ".tif", ".tiff"}:
        return "实验数据与源码", "T2"
    return "其他资料", "T3"


def scan_workspace(project: Path, ignore_patterns=None):
    """全量扫描工作区（绝不静默截断）。高信号文件逐一登记；>15个同类散装图/数据目录按目录聚合计数。"""
    ignore_patterns = ignore_patterns if ignore_patterns is not None else load_kb_ignore(project)
    all_files = []
    high_signal = []
    bulk_by_dir = defaultdict(list)

    for root, dirs, files in os.walk(project):
        dirs[:] = sorted(d for d in dirs if d not in IGNORE_DIRS and not d.startswith("."))
        for fname in sorted(files):
            full = Path(root) / fname
            rel = full.relative_to(project)
            rel_posix = rel.as_posix()
            if is_ignored(rel_posix, fname, ignore_patterns):
                continue
            bucket, tier = classify_file(rel)
            ext = rel.suffix.lower()
            rec = {"path": rel_posix, "bucket": bucket, "tier": tier, "ext": ext, "high_signal": ext in HIGH_SIGNAL_EXTS}
            all_files.append(rec)
            if rec["high_signal"]:
                high_signal.append(rec)
            elif ext in BULK_DATA_EXTS:
                bulk_by_dir[rel.parent.as_posix()].append(rec)

    items = []
    grouped_dirs = []
    # 1. 高信号文件全部逐条保留
    for rec in high_signal:
        items.append((rec["path"], rec["bucket"], rec["tier"], "file"))
    # 2. 散装图/数据目录：>BULK_GROUP_THRESHOLD 聚合为1条目录资产，否则逐条保留
    bulk_paths_handled = set()
    for d, recs in sorted(bulk_by_dir.items()):
        if len(recs) > BULK_GROUP_THRESHOLD:
            ext_counts = Counter(r["ext"] for r in recs)
            summary = ", ".join(f"{cnt} {e}" for e, cnt in sorted(ext_counts.items()))
            label = f"{d}/" if d != "." else "./"
            bucket = recs[0]["bucket"]
            tier = "T1" if any(r["tier"] == "T1" for r in recs) else "T2"
            items.append((f"{label} [{summary}]", bucket, tier, "bulk_dir"))
            grouped_dirs.append({"dir": label, "count": len(recs), "summary": summary})
            for r in recs:
                bulk_paths_handled.add(r["path"])
        else:
            for r in recs:
                items.append((r["path"], r["bucket"], r["tier"], "file"))
                bulk_paths_handled.add(r["path"])
    # 3. 其余未归入 high_signal 或 bulk 的文件（如 .pptx/.py/.html 等）
    for rec in all_files:
        if not rec["high_signal"] and rec["path"] not in bulk_paths_handled:
            items.append((rec["path"], rec["bucket"], rec["tier"], "file"))

    items.sort(key=lambda x: (BUCKET_ORDER.get(x[1], 9), x[0]))
    return {
        "all_files": all_files,
        "high_signal": high_signal,
        "items": items,
        "grouped_dirs": grouped_dirs,
    }


def _match_draft_paths(project: Path, meta: dict):
    patterns = (meta or {}).get("draft_paths") or ["chapters/*.md"]
    drafts = set()
    for pat in patterns:
        for p in project.glob(pat):
            if p.is_file() and ".paper" not in p.parts:
                try:
                    drafts.add(p.resolve().relative_to(project.resolve()).as_posix())
                except ValueError:
                    pass
    return drafts


def audit_kb(project_dir):
    """全库覆盖率审计：找出未被 kb-index.md 显式登记的高信号文件与漏配 kb_roots。"""
    project = Path(project_dir).resolve()
    paper_dir = project / ".paper"
    meta_path = paper_dir / "meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
    kb_path = paper_dir / "kb-index.md"
    kb_text = kb_path.read_text(encoding="utf-8") if kb_path.exists() else ""

    scan = scan_workspace(project)
    draft_rels = _match_draft_paths(project, meta)

    indexed_tokens = set()
    for m in re.finditer(r"`([^`\n]+)`", kb_text):
        tok = m.group(1).strip()
        if "/" in tok or "." in tok:
            indexed_tokens.add(tok.rstrip("/"))
    indexed_files = []
    unindexed_files = []

    for rec in scan["high_signal"]:
        rel = rec["path"]
        if rel in draft_rels:
            continue
        fname = Path(rel).name
        is_hit = (rel in kb_text) or (rel in indexed_tokens) or (fname in kb_text)
        if is_hit:
            indexed_files.append(rel)
        else:
            unindexed_files.append({"path": rel, "bucket": rec["bucket"], "tier": rec["tier"]})

    kb_roots = meta.get("kb_roots") or ["."]
    norm_roots = {r.strip().rstrip("/") for r in kb_roots}
    missing_kb_roots = []
    if "." not in norm_roots:
        top_dirs = sorted({Path(r["path"]).parts[0] for r in scan["high_signal"] if len(Path(r["path"]).parts) > 1})
        for td in top_dirs:
            if td not in norm_roots and not any(nr.startswith(td + "/") for nr in norm_roots):
                missing_kb_roots.append(td)

    total_hs = len(indexed_files) + len(unindexed_files)
    coverage_pct = round((len(indexed_files) / total_hs) * 100.0, 1) if total_hs else 100.0

    warnings = []
    if not kb_path.exists():
        warnings.append("缺 .paper/kb-index.md，尚未建立知识库索引")
    if missing_kb_roots:
        warnings.append(f"meta.json 的 kb_roots 未包含以下含高信号文件的顶层目录：{', '.join(missing_kb_roots)}")
    if unindexed_files:
        warnings.append(f"共有 {len(unindexed_files)}/{total_hs} 份高信号文件尚未在 .paper/kb-index.md 中显式登记")

    return {
        "project": str(project),
        "total_files": len(scan["all_files"]),
        "high_signal_total": total_hs,
        "indexed_high_signal": len(indexed_files),
        "unindexed_high_signal_count": len(unindexed_files),
        "coverage_pct": coverage_pct,
        "bulk_grouped_dirs": scan["grouped_dirs"],
        "missing_kb_roots": missing_kb_roots,
        "unindexed_high_signal": unindexed_files,
        "warnings": warnings,
    }


def build_kb_index_markdown(scan_res):
    items = scan_res["items"]
    total_files = len(scan_res["all_files"])
    hs_count = len(scan_res["high_signal"])
    grouped = scan_res["grouped_dirs"]

    lines = [
        "# 按章反查知识库索引（L1 知识地图）",
        "",
        "> 信任等级：`T1` 实测/源码/复核终版/审定稿 > `T2` 核验文献/审定小论文/中期稿 > `T3` 探索期笔记草稿（只参考思路，禁抄数值） > `T0` 废弃/占位/mock（禁引红线）。",
        "> 本表由全量扫描生成（无截断，超 15 个散装图/数据目录已自动折叠）。请核定适用章节、补齐提要与冲突裁决。",
        "",
        "## 0. 全库覆盖率审计摘要",
        f"- 扫描范围：全工作区共 `{total_files}` 个有效文件（高信号文档 `{hs_count}` 份；散装批量聚合目录 `{len(grouped)}` 个）",
        "- 已知外部缺口（本地库尚缺、待作者补充或确认）：`<请核查并填写，如关键实验数据或核心文献原文>`",
        "",
        "## 1. 全库资产清单（按四桶归类）",
        "",
        "| ID | 资产路径 | 桶别 | 初始信任等级 | 适用章节 | 一句话内容提要 |",
        "| :--- | :--- | :--- | :---: | :--- | :--- |",
    ]
    if not items:
        lines.append("| KB-01 | `<待补充>` | 文献库 | T2 | 第1章 | `<当前目录暂无已扫描文件>` |")
    else:
        for i, (rel, bucket, tier, _kind) in enumerate(items, 1):
            lines.append(f"| KB-{i:02d} | `{rel}` | {bucket} | {tier} | `<待映射>` | `<待补提要>` |")

    lines.extend([
        "",
        "## 2. 冲突裁决记录（多版本不一致时必记）",
        "",
        "| 冲突点 | 冲突文件 A | 冲突文件 B | 裁决真值 | 裁决依据 |",
        "| :--- | :--- | :--- | :--- | :--- |",
        "| `<无或待填>` | `-` | `-` | `-` | `-` |",
        "",
        "## 3. 按章写前必读清单（写前精准装载，控制上下文体积）",
        "- **第 1 章**：`core-facts.md` + `voice-profile.md` + `KB-xx`",
        "- **第 2 章**：`core-facts.md` + `chapter-memory.md` + `KB-xx`",
        "- **第 3 章**：`core-facts.md` + `chapter-memory.md` + `KB-xx`",
        "",
    ])
    return "\n".join(lines)


def init_project(project_dir, lang="zh", genre="journal_conf", discipline="stem",
                 profile="light", output_target="markdown", title=None, force=False):
    project = Path(project_dir).resolve()
    project.mkdir(parents=True, exist_ok=True)
    paper_dir = project / ".paper"
    paper_dir.mkdir(parents=True, exist_ok=True)
    (paper_dir / "snapshots").mkdir(parents=True, exist_ok=True)

    created, skipped = [], []

    # 1. meta.json
    meta_path = paper_dir / "meta.json"
    if not meta_path.exists() or force:
        meta = json.loads((TPL_DIR / "meta.json").read_text(encoding="utf-8"))
        meta["title"] = title or project.name
        meta["lang"] = lang
        meta["genre"] = genre
        meta["discipline"] = discipline
        meta["citation_style"] = DEFAULT_CSTYLE.get((lang, discipline), "gbt7714_numeric" if lang == "zh" else "ieee_numeric")
        meta["gate_profile"] = profile
        meta["output_target"] = output_target
        meta["target_chars"] = DEFAULT_TARGET_CHARS.get(genre, 8000)
        meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        created.append(".paper/meta.json")
    else:
        skipped.append(".paper/meta.json")

    # 2. kb-index.md (全量无截断四桶扫描)
    kb_path = paper_dir / "kb-index.md"
    scan_res = scan_workspace(project)
    if not kb_path.exists() or force:
        kb_path.write_text(build_kb_index_markdown(scan_res), encoding="utf-8")
        created.append(".paper/kb-index.md")
    else:
        skipped.append(".paper/kb-index.md")

    # 3. Remaining template cards
    copy_map = [
        ("core-facts.md", "core-facts.md"),
        ("chapter-memory.md", "chapter-memory.md"),
        ("voice-profile.md", "voice-profile.md"),
        ("source-pool.md", "source-pool.md"),
        ("progress.md", "progress.md"),
        ("refs.sample.json", "refs.json"),
        ("lock-terms.sample.txt", "lock-terms.txt"),
    ]
    for src_name, dst_name in copy_map:
        dst = paper_dir / dst_name
        src = TPL_DIR / src_name
        if not dst.exists() or force:
            shutil.copyfile(src, dst)
            created.append(f".paper/{dst_name}")
        else:
            skipped.append(f".paper/{dst_name}")

    return {
        "project": str(project),
        "scanned_files": len(scan_res["all_files"]),
        "high_signal_files": len(scan_res["high_signal"]),
        "bulk_grouped_dirs": len(scan_res["grouped_dirs"]),
        "created": created,
        "skipped": skipped,
    }


def main():
    ap = argparse.ArgumentParser(description="Initialize <PROJECT>/.paper/ memory cards and run full KB coverage audit.")
    ap.add_argument("project", nargs="?", default=".")
    ap.add_argument("--audit", action="store_true", help="Run full-workspace KB coverage audit without modifying files.")
    ap.add_argument("--lang", default="zh", choices=["zh", "en"])
    ap.add_argument("--genre", default="journal_conf", choices=["journal_conf", "thesis", "review", "proposal"])
    ap.add_argument("--discipline", default="stem", choices=["stem", "medical", "law", "hss_empirical", "hss_humanities"])
    ap.add_argument("--profile", default="light", choices=["light", "strict"])
    ap.add_argument("--output-target", default="markdown", choices=["markdown", "docx", "latex"])
    ap.add_argument("--title", default=None)
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    if a.audit:
        res = audit_kb(a.project)
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0
    res = init_project(
        a.project,
        lang=a.lang,
        genre=a.genre,
        discipline=a.discipline,
        profile=a.profile,
        output_target=a.output_target,
        title=a.title,
        force=a.force,
    )
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
