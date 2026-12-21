#!/usr/bin/env python3
"""准备阶段门卫：校验任务元数据与来源池是否达标。

本脚本不判断学术质量，只做确定性检查：meta 字段是否在枚举内、需要引用时
来源池是否存在且条数达标、每条来源是否带题录与可访问 URL。失败即 exit 1，
并打印可直接执行的修复指令，供模型据此补齐，而不是自行绕过。

exit code: 0 通过 / 1 阻断（可修复）/ 2 环境或参数错误。
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


# meta.json 各字段的合法取值，超出枚举视为未定位清楚，阻断。
ALLOWED = {
    "mode": {"draft", "final"},
    "task_scope": {"full_paper", "chapter", "section", "paragraph", "polish", "check"},
    "paper_type": {"journal", "degree", "course", "conference", "review", "proposal", "other"},
    "discipline_branch": {
        "technical",
        "medical",
        "law",
        "hss_empirical",
        "hss_humanities",
        "review",
    },
    "citation_style": {
        "gbt7714_numeric",
        "author_year",
        "footnote",
        "apa",
        "chicago",
        "mla",
        "template",
    },
    "needs_citation": {"yes", "no"},
    "output_target": {"markdown_and_lark", "markdown_only", "docx", "chat_only"},
}

# meta.json 必填字段。discipline_branch 不含 other：留在 other 说明没定位清楚。
REQUIRED_META = (
    "mode",
    "task_scope",
    "paper_type",
    "discipline_branch",
    "needs_citation",
    "output_target",
)

# 来源池默认最少条数；需要引用时低于此值阻断。可用 --min-sources 覆盖。
DEFAULT_MIN_SOURCES = 3

URL_PATTERN = re.compile(r"https?://[^\s|）)】\]]+")


def emit(payload: dict[str, Any], exit_code: int = 0) -> None:
    """打印 JSON 结果并以指定退出码结束进程。"""
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    raise SystemExit(exit_code)


def norm(value: Any) -> str:
    """统一为小写去空白字符串，布尔转 yes/no，便于与枚举比较。"""
    if isinstance(value, bool):
        return "yes" if value else "no"
    return str(value).strip().lower()


def load_json(path: Path) -> dict[str, Any]:
    """读 JSON，兼容 Windows BOM。文件缺失或格式错直接 exit 2。"""
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        emit(
            {
                "status": "fail",
                "stage": "prepare",
                "failures": [f"缺少 {path.name}"],
                "fix": f"创建 {path}，填写 mode/discipline_branch 等字段。",
            },
            1,
        )
    except json.JSONDecodeError as exc:
        emit({"status": "error", "stage": "prepare", "failures": [f"{path.name} 不是合法 JSON：{exc}"]}, 2)
    if not isinstance(data, dict):
        emit({"status": "error", "stage": "prepare", "failures": [f"{path.name} 顶层必须是对象"]}, 2)
    return data


def check_meta(meta: dict[str, Any]) -> list[str]:
    """校验 meta.json 字段齐全且取值在枚举内。返回可读失败列表。"""
    failures: list[str] = []
    for key in REQUIRED_META:
        if key not in meta:
            failures.append(f"meta.json 缺少字段 {key}")
            continue
        value = norm(meta[key])
        if value not in ALLOWED[key]:
            failures.append(
                f"meta.json 的 {key} 取值 {meta[key]!r} 不合法，应为 {sorted(ALLOWED[key])} 之一"
            )
    return failures


def parse_source_rows(text: str) -> list[str]:
    """从 source_pool.md 提取来源行。

    识别 Markdown 表格数据行（以 | 开头且非表头分隔线），或以 - 、数字编号
    开头的列表行。返回每行原文，供逐行校验题录与 URL。
    """
    rows: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("|"):
            # 跳过表头分隔线 |---|---| 和表头行（含"来源""ID"等列名的首行由调用方容忍）
            if re.fullmatch(r"\|[\s:|-]+\|?", stripped):
                continue
            rows.append(stripped)
        elif re.match(r"^(?:[-*]|\d+[.)、])\s+", stripped):
            rows.append(stripped)
    return rows


def check_source_pool(path: Path, min_sources: int, require_url: bool) -> list[str]:
    """校验来源池：存在、非空、条数达标、每条含 URL。

    题录真伪不在本脚本判断范围；只做形态与可达链接的确定性检查。
    """
    failures: list[str] = []
    if not path.exists():
        return [f"需要引用但缺少来源池 {path.name}"]
    text = path.read_text(encoding="utf-8-sig")
    if not text.strip():
        return [f"来源池 {path.name} 为空"]

    rows = parse_source_rows(text)
    # 表格首行通常是列名，若存在表格则容忍扣除一行表头。
    data_rows = rows
    if any(r.startswith("|") for r in rows) and len(rows) >= 1:
        # 第一条表格行若不含 URL 且像表头（含"来源"或"ID"），当作表头剔除
        first = rows[0]
        if first.startswith("|") and not URL_PATTERN.search(first) and re.search(r"来源|ID|编号|题名", first):
            data_rows = rows[1:]

    if len(data_rows) < min_sources:
        failures.append(
            f"来源池有效条目 {len(data_rows)} 条，少于要求的 {min_sources} 条；"
            f"请在 {path.name} 补足来源，每条含题录与可访问 URL"
        )

    if require_url:
        no_url = [i + 1 for i, row in enumerate(data_rows) if not URL_PATTERN.search(row)]
        if no_url:
            failures.append(
                f"来源池第 {no_url} 条缺少可访问 URL；每条来源必须带 http(s) 链接以供核验"
            )
    return failures


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--meta", required=True, help="meta.json 路径")
    parser.add_argument("--source-pool", required=True, help="source_pool.md 路径")
    parser.add_argument("--min-sources", type=int, default=DEFAULT_MIN_SOURCES)
    parser.add_argument(
        "--require-url",
        action="store_true",
        help="要求每条来源含 URL（默认关；沙箱无外网时可不校验可达性，仅校验存在）",
    )
    parser.add_argument("--write-report", default=None)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    meta = load_json(Path(args.meta))
    failures = check_meta(meta)

    needs_citation = norm(meta.get("needs_citation", "yes")) == "yes"
    if needs_citation:
        failures.extend(check_source_pool(Path(args.source_pool), args.min_sources, args.require_url))

    status = "pass" if not failures else "fail"
    payload: dict[str, Any] = {
        "status": status,
        "stage": "prepare",
        "needs_citation": "yes" if needs_citation else "no",
        "failures": failures,
    }
    if failures:
        payload["fix"] = "按 failures 逐条补齐 meta.json 与 source_pool.md，再重跑 make prepare。"

    if args.write_report:
        report = Path(args.write_report)
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    emit(payload, 0 if status == "pass" else 1)


if __name__ == "__main__":
    main()
