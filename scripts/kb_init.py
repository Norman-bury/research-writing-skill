#!/usr/bin/env python3
"""kb_init.py — 扫描论文项目目录并初始化 <PROJECT>/.paper/ 四件套与知识库初步索引。
用法：
  python3 scripts/kb_init.py /path/to/project [--lang zh|en] [--genre thesis] [--discipline stem] [--profile light|strict]
"""
import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
TPL_DIR = SKILL / "templates" / "project-init"

IGNORE_DIRS = {".git", ".paper", ".workflow", "node_modules", "__pycache__", ".venv", "venv", ".pytest_cache"}
IGNORE_FILES = {".DS_Store", "Thumbs.db"}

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

T0_HINTS = re.compile(r"(mock_|synthetic_|placeholder|simulated|unverified_draft|废弃|作废|deprecated|old_|_old|backup|bak|tmp|temp)", re.I)
T1_HINTS = re.compile(r"(复核|final|verified|实测|eval|metric|result|table|summary|定稿)", re.I)


def classify_file(rel_path: Path):
    s = str(rel_path)
    ext = rel_path.suffix.lower()
    if T0_HINTS.search(s):
        return "废弃/占位候选", "T0"
    if ext in {".csv", ".tsv", ".xlsx", ".xls", ".json", ".py", ".r", ".m", ".ipynb", ".npz", ".parquet"}:
        tier = "T1" if (ext in {".csv", ".tsv", ".xlsx", ".json"} or T1_HINTS.search(s)) else "T2"
        return "实验数据与源码", tier
    if ext in {".bib", ".ris", ".enw"} or re.search(r"(文献|ref|literature|paper|综述|bib|pdf)", s, re.I) and ext in {".pdf", ".md", ".txt"}:
        return "文献库", "T2"
    if re.search(r"(模板|模版|template|格式|规范|\.cls|\.bst|\.sty)", s, re.I) or ext in {".cls", ".bst", ".sty", ".dotx"}:
        return "模板与格式规范", "T2"
    if ext in {".docx", ".doc", ".tex", ".md", ".txt"}:
        tier = "T1" if T1_HINTS.search(s) else "T2"
        return "历史手稿与经验", tier
    return "其他资料", "T3"


def scan_workspace(project: Path, limit=120):
    items = []
    for root, dirs, files in os.walk(project):
        dirs[:] = sorted(d for d in dirs if d not in IGNORE_DIRS and not d.startswith("."))
        for fname in sorted(files):
            if fname in IGNORE_FILES or fname.startswith("~$"):
                continue
            full = Path(root) / fname
            rel = full.relative_to(project)
            bucket, tier = classify_file(rel)
            items.append((rel.as_posix(), bucket, tier))
            if len(items) >= limit:
                return items, True
    return items, False


def build_kb_index_markdown(items, truncated):
    lines = [
        "# 按章反查知识库索引（L1 知识地图）",
        "",
        "> 信任等级：`T1` 实测/源码/复核终版 > `T2` 核验文献/审定稿 > `T3` 探索期笔记草稿（不直接抄数字） > `T0` 废弃/占位/mock（禁引红线）。",
        "> 以下由 `scripts/kb_init.py` 初扫生成，请结合实际内容人工复核各条信任等级、适用章节与冲突裁决。",
        "",
        "## 1. 全库资产清单（按四桶归类）",
        "",
        "| ID | 资产路径 | 桶别 | 初始信任等级 | 适用章节 | 一句话内容提要 |",
        "| :--- | :--- | :--- | :---: | :--- | :--- |",
    ]
    if not items:
        lines.append("| KB-01 | `<待补充>` | 文献库 | T2 | 第1章 | `<当前目录暂无已扫描文件>` |")
    else:
        for i, (rel, bucket, tier) in enumerate(items, 1):
            lines.append(f"| KB-{i:02d} | `{rel}` | {bucket} | {tier} | `<待映射>` | `<待补提要>` |")
    if truncated:
        lines.append("")
        lines.append("> 注：工作区文件数超过初扫上限，已截断展示前若干条，可按需手动补充关键资产。")
    lines.extend([
        "",
        "## 2. 冲突裁决记录（多版本不一致时必记）",
        "",
        "| 冲突点 | 冲突文件 A | 冲突文件 B | 裁决真值 | 裁决依据 |",
        "| :--- | :--- | :--- | :--- | :--- |",
        "| `<无或待填>` | `-` | `-` | `-` | `-` |",
        "",
        "## 3. 按章必读清单（写前精准装载）",
        "- **第 1 章**：必读 `KB-xx`；风格锚点见 `.paper/voice-profile.md`",
        "- **第 2 章**：必读 `KB-xx`",
        "- **第 3 章**：必读 `KB-xx`",
        "",
    ])
    return "\n".join(lines)


def init_project(project_dir, lang="zh", genre="journal_conf", discipline="stem",
                 profile="light", output_target="markdown", title=None, force=False):
    project = Path(project_dir).resolve()
    project.mkdir(parents=True, exist_ok=True)
    paper_dir = project / ".paper"
    paper_dir.mkdir(parents=True, exist_ok=True)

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

    # 2. kb-index.md (with real directory scan)
    kb_path = paper_dir / "kb-index.md"
    items, truncated = scan_workspace(project)
    if not kb_path.exists() or force:
        kb_path.write_text(build_kb_index_markdown(items, truncated), encoding="utf-8")
        created.append(".paper/kb-index.md")
    else:
        skipped.append(".paper/kb-index.md")

    # 3. Remaining template cards
    copy_map = [
        ("core-facts.md", "core-facts.md"),
        ("chapter-memory.md", "chapter-memory.md"),
        ("voice-profile.md", "voice-profile.md"),
        ("source-pool.md", "source-pool.md"),
        ("thinking-map.md", "thinking-map.md"),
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

    return {"project": str(project), "scanned_files": len(items), "created": created, "skipped": skipped}


def main():
    ap = argparse.ArgumentParser(description="Initialize <PROJECT>/.paper/ memory cards and KB index.")
    ap.add_argument("project", nargs="?", default=".")
    ap.add_argument("--lang", default="zh", choices=["zh", "en"])
    ap.add_argument("--genre", default="journal_conf", choices=["journal_conf", "thesis", "review", "proposal"])
    ap.add_argument("--discipline", default="stem", choices=["stem", "medical", "law", "hss_empirical", "hss_humanities"])
    ap.add_argument("--profile", default="light", choices=["light", "strict"])
    ap.add_argument("--output-target", default="markdown", choices=["markdown", "docx", "latex"])
    ap.add_argument("--title", default=None)
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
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
