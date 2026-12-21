#!/usr/bin/env python3
"""交付阶段读回校验（英文侧）：检查飞书文档回读 XML 是否合格。

纯读回校验：标题存在、有 References、英文文内引用可见、禁用花哨块、无坏占位、
无验真中间痕迹。供 Makefile 的 deliver 目标在 lark-cli 读回后调用。

exit code: 0 通过 / 1 阻断 / 2 环境或参数错误。
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


RICH_BLOCK_BANNED = ("<callout", "<grid", "<button", "<card", "<admonition")
BAD_PLACEHOLDERS = ("insert here", "your text here", "TODO", "TBD", "placeholder")
VERIFICATION_ARTIFACTS = ("scout_handoff", "code_trace", "authority_signal", "quality_basis", "reverification")


def emit(payload: dict[str, Any], exit_code: int = 0) -> None:
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    raise SystemExit(exit_code)


def has_english_citation(xml: str) -> bool:
    # 作者-年份 (Smith, 2020) / (Smith & Lee, 2020) / 编号 [1]
    return bool(re.search(r"\([A-Z][A-Za-z]+(?:\s+(?:&|and|et al\.?)[^)]*)?,?\s*\d{4}[a-z]?\)", xml)) \
        or bool(re.search(r"\[\d+\]", xml))


def check_doc(xml: str, require_tables: bool) -> tuple[list[str], dict[str, Any]]:
    failures: list[str] = []
    metrics: dict[str, Any] = {}

    metrics["has_title"] = "<title" in xml or re.search(r"<h1\b", xml) is not None
    metrics["has_references"] = bool(re.search(r"\b(References|Works Cited|Bibliography)\b", xml))
    metrics["has_table"] = "<table" in xml or "<sheet" in xml
    metrics["has_citation"] = has_english_citation(xml)
    metrics["banned_blocks"] = [t for t in RICH_BLOCK_BANNED if t in xml]
    metrics["bad_placeholders"] = [t for t in BAD_PLACEHOLDERS if t.lower() in xml.lower()]
    metrics["verification_artifacts"] = [t for t in VERIFICATION_ARTIFACTS if t in xml.lower()]

    if not metrics["has_title"]:
        failures.append("飞书文档未检测到标题或一级标题。")
    if metrics["has_references"] and not metrics["has_citation"]:
        failures.append("飞书文档有 References，但未检测到文内引用（作者-年份或编号）。")
    if require_tables and not metrics["has_table"]:
        failures.append("本次要求验收表格，但飞书文档未检测到表格。")
    if metrics["banned_blocks"]:
        failures.append(f"飞书文档存在禁用花哨布局：{metrics['banned_blocks']}")
    if metrics["bad_placeholders"]:
        failures.append(f"飞书文档存在占位或未完成标记：{metrics['bad_placeholders']}")
    if metrics["verification_artifacts"]:
        failures.append(f"飞书文档残留验真中间痕迹：{metrics['verification_artifacts']}")

    return failures, metrics


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--xml", required=True, help="读回的飞书文档 XML 文件")
    parser.add_argument("--require-tables", action="store_true")
    parser.add_argument("--write-report", default=None)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    xml = Path(args.xml).read_text(encoding="utf-8-sig")
    failures, metrics = check_doc(xml, args.require_tables)
    payload = {
        "status": "pass" if not failures else "fail",
        "stage": "deliver",
        "failures": failures,
        "result": metrics,
    }
    if failures:
        payload["fix"] = "修复飞书文档内容后重新读回校验；花哨块、占位与验真痕迹必须清除。"
    if args.write_report:
        report = Path(args.write_report)
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    emit(payload, 0 if payload["status"] == "pass" else 1)


if __name__ == "__main__":
    main()
