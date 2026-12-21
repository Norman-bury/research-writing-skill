#!/usr/bin/env python3
"""三态判定层（英文侧）：只读 .workflow 物理产物，给出最终交付状态。

模型不得自行总结完成度，最终回答必须以本脚本结论为准。判定只看真实文件。三态：

- PASS：正文检查通过，且飞书已交付（或用户显式跳过），交付完成。
- BLOCKED：最早未满足的阶段及其修复指令；流程卡住，未交付。
- DRAFT_ONLY：正文文件存在但检查未过或未交付；只是未验收草稿，禁止称完成。

另透传 prepare 阶段的验真模式（online/offline/degraded），在 PASS 时如实标注
文献真实性是否已联网核验，不假装验过。

exit code: 0 表示 PASS，1 表示 BLOCKED 或 DRAFT_ONLY，2 环境错误。
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def emit(payload: dict[str, Any], exit_code: int = 0) -> None:
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    raise SystemExit(exit_code)


def load_report(path: Path) -> dict[str, Any] | None:
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError:
        return None
    return data if isinstance(data, dict) else None


def non_empty(path: Path) -> bool:
    return path.exists() and bool(path.read_text(encoding="utf-8-sig").strip())


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workflow", default=".workflow", help=".workflow 目录")
    parser.add_argument("--allow-lark-skip", action="store_true", help="用户明确跳过飞书时启用")
    return parser


def verification_note(prepare_report: dict[str, Any] | None) -> str:
    if not prepare_report:
        return ""
    mode = prepare_report.get("verification_mode", "")
    if mode in {"degraded", "offline"}:
        return f"注意：文献真实性未联网核验（{mode}）。{prepare_report.get('verification_note', '')}"
    if mode == "online":
        return prepare_report.get("verification_note", "文献已联网核验")
    return ""


def main() -> None:
    args = build_parser().parse_args()
    wf = Path(args.workflow)

    prepare_report = load_report(wf / "prepare_check.json")
    draft_report = load_report(wf / "draft_check.json")
    lark_report = load_report(wf / "lark_check.json")

    draft_exists = non_empty(wf / "paper_draft.md")
    final_exists = non_empty(wf / "paper_final.md")

    if prepare_report is None:
        emit({"status": "BLOCKED", "stage": "prepare",
              "reason": "尚未通过准备阶段检查（缺 prepare_check.json）。",
              "next": "运行 make prepare，按提示补齐 meta.json 与候选文献 JSON。"}, 1)
    if prepare_report.get("status") != "pass":
        emit({"status": "BLOCKED", "stage": "prepare", "reason": "准备阶段检查未通过。",
              "failures": prepare_report.get("failures", []),
              "next": "按 failures 修正后重跑 make prepare。"}, 1)

    if not draft_exists:
        emit({"status": "BLOCKED", "stage": "write",
              "reason": "正文 paper_draft.md 不存在或为空。",
              "next": "写正文到 .workflow/paper_draft.md，然后运行 make write。"}, 1)

    if draft_report is None or draft_report.get("status") != "pass":
        emit({"status": "DRAFT_ONLY", "stage": "write",
              "reason": "正文存在但未通过写作检查，只是未验收草稿，不能称完成。",
              "failures": (draft_report or {}).get("failures", ["未运行 make write 检查"]),
              "next": "按 failures 修正 paper_draft.md，重跑 make write。"}, 1)

    note = verification_note(prepare_report)

    if args.allow_lark_skip:
        if not final_exists:
            emit({"status": "DRAFT_ONLY", "stage": "deliver",
                  "reason": "写作已过但缺终稿 paper_final.md。",
                  "next": "运行 make deliver 生成终稿（已跳过飞书）。"}, 1)
        emit({"status": "PASS", "stage": "deliver",
              "reason": "写作检查通过，终稿已生成，用户已跳过飞书交付。",
              "lark": "skipped_by_user", "verification": note}, 0)

    if not final_exists or lark_report is None:
        emit({"status": "DRAFT_ONLY", "stage": "deliver",
              "reason": "写作已过但尚未完成飞书交付与读回校验。",
              "next": "运行 make deliver 创建飞书文档并读回校验。"}, 1)
    if lark_report.get("status") != "pass":
        emit({"status": "BLOCKED", "stage": "deliver", "reason": "飞书读回校验未通过。",
              "failures": lark_report.get("failures", []),
              "next": "按 failures 修复飞书文档后重跑 make deliver。"}, 1)

    emit({"status": "PASS", "stage": "deliver",
          "reason": "写作检查通过，飞书文档已创建并读回校验通过。",
          "verification": note}, 0)


if __name__ == "__main__":
    main()
