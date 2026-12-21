#!/usr/bin/env python3
"""交付阶段读回校验：检查飞书文档回读 XML 是否与终稿一致。

搬运自旧 check_lark_doc.py，去掉 handoff 生成，只做纯读回校验：标题存在、
参考文献与文内引用匹配、禁用花哨块、坏占位符，按需校验表格/图占位/公式。
供 Makefile 的 deliver 目标在 lark-cli 读回后调用。

exit code: 0 通过 / 1 阻断 / 2 环境或参数错误。
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


# 学术文档禁用的花哨布局块。
RICH_BLOCK_BANNED = ("<callout", "<grid", "<button", "<card", "<admonition")

# 不应出现在正式交付文档里的占位或过程文字。
BAD_PLACEHOLDERS = ("将在此处插入", "此处插图", "用户自行替换", "请用户", "TODO")


def emit(payload: dict[str, Any], exit_code: int = 0) -> None:
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    raise SystemExit(exit_code)


def has_table(xml: str) -> bool:
    return "<table" in xml or "<sheet" in xml


def has_citation(xml: str, citation_style: str) -> bool:
    patterns = [
        r"\[\d+(?:[-,，]\s*\d+)*\]",
        r"[①②③④⑤⑥⑦⑧⑨⑩]",
    ]
    if citation_style in {"author_year", "apa", "chicago", "mla", "template"}:
        patterns.extend(
            [
                r"（[^（）]{1,30}，?\s*(?:19|20)\d{2}[a-z]?）",
                r"\([^()]{1,40},?\s*(?:19|20)\d{2}[a-z]?\)",
            ]
        )
    if citation_style == "footnote":
        patterns.append(r"注释|脚注|[①②③④⑤⑥⑦⑧⑨⑩]")
    return any(re.search(pattern, xml) for pattern in patterns)


def has_formula_source(xml: str) -> bool:
    return "$$" in xml or "<equation" in xml or "<formula" in xml or "\\(" in xml or "\\[" in xml


def check_doc(
    xml: str,
    citation_style: str,
    require_tables: bool,
    require_figures: bool,
    require_formula: bool,
) -> tuple[list[str], dict[str, Any]]:
    failures: list[str] = []
    metrics: dict[str, Any] = {}

    metrics["has_title"] = "<title" in xml or re.search(r"<h1\b", xml) is not None
    metrics["has_references"] = "参考文献" in xml or "References" in xml
    metrics["has_table"] = has_table(xml)
    metrics["has_citation"] = has_citation(xml, citation_style)
    metrics["has_formula_source"] = has_formula_source(xml)
    metrics["has_figure_placeholder"] = "待绘制" in xml and "内容要求" in xml
    metrics["banned_blocks"] = [token for token in RICH_BLOCK_BANNED if token in xml]
    metrics["bad_placeholders"] = [token for token in BAD_PLACEHOLDERS if token in xml]

    if not metrics["has_title"]:
        failures.append("飞书文档未检测到标题或一级标题。")
    if metrics["has_references"] and not metrics["has_citation"]:
        failures.append("飞书文档有参考文献，但未检测到文内引用标识。")
    if require_tables and not metrics["has_table"]:
        failures.append("本次要求验收表格，但飞书文档未检测到表格。")
    if require_figures and not metrics["has_figure_placeholder"]:
        failures.append("本次要求验收图占位，但飞书文档未检测到合格图占位（需含待绘制与内容要求）。")
    if require_formula and not metrics["has_formula_source"]:
        failures.append("本次要求验收公式，但飞书文档未检测到公式块或 LaTeX 源。")
    if metrics["banned_blocks"]:
        failures.append(f"飞书文档存在禁用花哨布局：{metrics['banned_blocks']}")
    if metrics["bad_placeholders"]:
        failures.append(f"飞书文档存在不合格占位或过程文字：{metrics['bad_placeholders']}")

    return failures, metrics


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--xml", required=True, help="读回的飞书文档 XML 文件")
    parser.add_argument("--citation-style", default="gbt7714_numeric")
    parser.add_argument("--require-tables", action="store_true")
    parser.add_argument("--require-figures", action="store_true")
    parser.add_argument("--require-formula", action="store_true")
    parser.add_argument("--write-report", default=None)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    xml = Path(args.xml).read_text(encoding="utf-8-sig")
    failures, metrics = check_doc(
        xml,
        args.citation_style,
        args.require_tables,
        args.require_figures,
        args.require_formula,
    )
    payload = {
        "status": "pass" if not failures else "fail",
        "stage": "deliver",
        "failures": failures,
        "result": metrics,
    }
    if failures:
        payload["fix"] = "修复飞书文档内容后重新读回校验；花哨块与占位文字必须清除。"
    if args.write_report:
        report = Path(args.write_report)
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    emit(payload, 0 if payload["status"] == "pass" else 1)


if __name__ == "__main__":
    main()
