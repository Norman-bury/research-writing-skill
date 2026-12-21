#!/usr/bin/env python3
"""写作阶段门卫（英文侧）：校验英文论文正文的确定性形态风险。

判定逻辑搬自旧 literature-verification/validate_run.py 的引用格式与章节顺序
检查，去掉 workflow 状态机依赖，改为读 meta.json + 直接扫正文。覆盖：
词数区间、章节顺序、引用体例（APA7/MLA9/Chicago18/Bluebook）标题与形态、
验真中间痕迹残留、默认体例禁 note 标记、正文禁列表。

不判断学术质量与论证对错。失败一次报全 + 可执行修复。
exit code: 0 通过 / 1 阻断 / 2 环境或参数错误。
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


# 验真中间字段，不得出现在正式论文正文/References 里。
VERIFICATION_ARTIFACTS = (
    "scout_handoff",
    "scout_verification_report",
    "verified_refs",
    "code_trace",
    "quality_basis",
    "authority_signal",
    "rejected_literature",
    "reverification",
)


def emit(payload: dict[str, Any], exit_code: int = 0) -> None:
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    raise SystemExit(exit_code)


def norm(value: Any) -> str:
    if isinstance(value, bool):
        return "yes" if value else "no"
    return str(value).strip().lower()


def load_json_optional(path: str | None) -> dict[str, Any]:
    if not path:
        return {}
    p = Path(path)
    if not p.exists():
        return {}
    try:
        data = json.loads(p.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def nonempty_lines(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.strip()]


def strip_markdown_heading(line: str) -> str:
    return re.sub(r"^#+\s*", "", line.strip()).strip()


def normalize_heading(value: str) -> str:
    value = re.sub(r"<[^>]+>", " ", value)
    value = strip_markdown_heading(value)
    value = re.sub(r"^[IVXLC]+\.\s+", "", value, flags=re.I)
    value = re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", value)
    value = re.sub(r"\s+", " ", value).strip().casefold()
    return value


def extract_headings(text: str) -> list[str]:
    headings: list[str] = []
    for match in re.finditer(r"<h[1-6][^>]*>(.*?)</h[1-6]>", text, flags=re.I | re.S):
        heading = normalize_heading(match.group(1))
        if heading:
            headings.append(heading)
    if headings:
        return headings
    for line in text.splitlines():
        if re.match(r"^\s{0,3}#{1,6}\s+", line):
            heading = normalize_heading(line)
            if heading:
                headings.append(heading)
    return headings


def first_heading_index(headings: list[str], patterns: list[str]) -> int:
    for index, heading in enumerate(headings):
        for pattern in patterns:
            if re.search(pattern, heading, flags=re.I):
                return index
    return -1


def check_section_order(text: str, failures: list[str]) -> None:
    """章节功能顺序：Literature Review → Framework → Methodology → Analysis →
    Discussion → Conclusion → References。缺失不罚，仅罚逆序。"""
    headings = extract_headings(text)
    if not headings:
        return
    literature_idx = first_heading_index(headings, [r"\bliterature review\b", r"\breview of literature\b"])
    theory_idx = first_heading_index(
        headings,
        [r"\btheoretical framework\b", r"\bconceptual framework\b", r"\banalytical framework\b", r"\bcore concepts?\b"],
    )
    method_idx = first_heading_index(headings, [r"\bmethodology\b", r"\bresearch design\b", r"\bmethods?\b"])
    analysis_idx = first_heading_index(headings, [r"\banalysis\b", r"\bresults?\b", r"\bfindings?\b"])
    discussion_idx = first_heading_index(headings, [r"\bdiscussion\b"])
    conclusion_idx = first_heading_index(headings, [r"\bconclusion\b"])
    references_idx = first_heading_index(headings, [r"\breferences\b", r"\bworks cited\b", r"\bbibliography\b", r"\bnotes\b"])

    if literature_idx == -1:
        return
    if theory_idx != -1 and theory_idx < literature_idx:
        failures.append("section order invalid: theoretical/core concepts appears before Literature Review.")
    if method_idx != -1 and method_idx < literature_idx:
        failures.append("section order invalid: Methodology appears before Literature Review.")
    ordered = [
        ("Literature Review", literature_idx),
        ("Framework", theory_idx),
        ("Methodology", method_idx),
        ("Analysis", analysis_idx),
        ("Discussion", discussion_idx),
        ("Conclusion", conclusion_idx),
        ("References", references_idx),
    ]
    present = [(name, idx) for name, idx in ordered if idx != -1]
    for (left_name, left_idx), (right_name, right_idx) in zip(present, present[1:]):
        if left_idx > right_idx:
            failures.append(f"section order invalid: {left_name} appears after {right_name}.")


def check_verification_artifacts(text: str, failures: list[str]) -> None:
    lowered = text.lower()
    for term in VERIFICATION_ARTIFACTS:
        if term in lowered:
            failures.append(f"正文残留验真中间字段：{term}（正式论文不得出现验真留痕）")


def check_forbidden_notes(lines: list[str], failures: list[str], style: str) -> None:
    """默认 APA/MLA/Chicago 作者-年份不得用编号脚注或 Id./Ibid./supra note。"""
    if style == "bluebook":
        return
    for pattern, name in ((r"\bId\.", "Id."), (r"\b[Ii]bid\.", "Ibid."), (r"\bsupra note\b", "supra note")):
        for idx, line in enumerate(lines, start=1):
            if re.search(pattern, line):
                failures.append(f"line {idx} contains forbidden notes marker for {style}: {name}")
                break
    numbered = [l for l in lines if re.match(r"^\d+\.\s+[A-Z]", l)]
    if len(numbered) >= 3:
        failures.append(f"{style} default author-date must not use a numbered footnote/endnote list.")


def check_references_title(lines: list[str], style: str, failures: list[str]) -> None:
    """References 段标题与形态按体例校验。"""
    ref_idx = next((i for i, l in enumerate(lines) if strip_markdown_heading(l).lower() in
                    {"references", "works cited", "bibliography", "notes", "reference list"}), -1)
    if ref_idx == -1:
        return  # 无 References 段由 needs_citation 逻辑另管
    title = strip_markdown_heading(lines[ref_idx]).lower()
    if style == "apa7" and title not in {"references"}:
        failures.append("APA 7 参考文献段标题必须是 'References'。")
    if style == "mla9" and title not in {"works cited"}:
        failures.append("MLA 9 参考文献段标题必须是 'Works Cited'。")
    if style == "chicago18" and title not in {"references", "bibliography", "reference list", "notes"}:
        failures.append("Chicago 18 参考文献段标题应为 References/Bibliography/Notes 之一。")
    entries = [l for l in lines[ref_idx + 1:] if l]
    if style in {"apa7", "chicago18"} and entries:
        if any(re.match(r"^\d+\.\s+", e) for e in entries):
            failures.append(f"{style} 参考文献不得为编号 notes 列表。")


def check_no_lists(text: str, failures: list[str]) -> None:
    """英文论文正文不得用有序/无序列表（主 SKILL 规则），References 段除外。"""
    body = re.split(r"(?im)^#{1,3}\s*(references|works cited|bibliography|notes)\s*$", text)[0]
    bullet = len(re.findall(r"(?m)^\s{0,3}[-*+]\s+\S", body))
    ordered = len(re.findall(r"(?m)^\s{0,3}\d+\.\s+\S", body))
    if bullet + ordered >= 3:
        failures.append(
            f"正文疑似使用列表拼凑（无序 {bullet} 项、有序 {ordered} 项）；"
            f"英文论文正文应为连贯论述，类别/变量/步骤改用表格"
        )


def count_words(text: str) -> int:
    body = re.split(r"(?im)^#{1,3}\s*references\s*$", text)[0]
    return len(re.findall(r"[A-Za-z][A-Za-z'-]*", body))


def validate(text: str, meta: dict[str, Any], min_words: int, max_words: int) -> dict[str, Any]:
    failures: list[str] = []
    warnings: list[str] = []
    style = norm(meta.get("citation_style", "apa7")) or "apa7"
    needs_citation = norm(meta.get("needs_citation", "yes")) == "yes"

    if not text.strip():
        emit(
            {
                "status": "fail",
                "stage": "write",
                "failures": ["正文为空；请把论文正文写入 paper_draft.md"],
                "fix": "在 .workflow/paper_draft.md 写入正文后重跑 make write。",
            },
            1,
        )

    lines = nonempty_lines(text)
    word_count = count_words(text)
    if word_count < min_words:
        failures.append(f"正文词数 {word_count}，低于下限 {min_words}；还需补约 {min_words - word_count} 词的实质内容")
    if word_count > max_words:
        failures.append(f"正文词数 {word_count}，超过上限 {max_words}；需删约 {word_count - max_words} 词")

    check_section_order(text, failures)
    check_verification_artifacts(text, failures)
    check_forbidden_notes(lines, failures, style)
    check_no_lists(text, failures)

    if needs_citation:
        has_ref_section = any(strip_markdown_heading(l).lower() in
                              {"references", "works cited", "bibliography", "notes", "reference list"} for l in lines)
        has_in_text = bool(re.search(r"\([A-Z][A-Za-z]+(?:\s+(?:&|and|et al\.?)[^)]*)?,?\s*\d{4}[a-z]?\)", text)) \
            or bool(re.search(r"\[\d+\]", text))
        if not has_ref_section:
            failures.append("需要引用但正文缺少 References 段。")
        if not has_in_text:
            warnings.append("未检测到文内引用（作者-年份或编号）；确认文献性判断已标注来源。")
        check_references_title(lines, style, failures)

    payload = {
        "status": "pass" if not failures else "fail",
        "stage": "write",
        "failures": failures,
        "warnings": warnings,
        "result": {
            "citation_style": style,
            "word_count": word_count,
            "headings": extract_headings(text)[:20],
        },
    }
    if failures:
        payload["fix"] = "按 failures 修正 .workflow/paper_draft.md，再重跑 make write。"
    return payload


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="正文 Markdown 文件")
    parser.add_argument("--meta", default=None, help="meta.json 路径")
    parser.add_argument("--citation-style", default=None, choices=("apa7", "mla9", "chicago18", "bluebook"))
    parser.add_argument("--min-words", type=int, default=300, help="正文英文词数下限")
    parser.add_argument("--max-words", type=int, default=12000, help="正文英文词数上限")
    parser.add_argument("--write-report", default=None)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    text = Path(args.input).read_text(encoding="utf-8-sig")
    meta = load_json_optional(args.meta)
    if args.citation_style:
        meta["citation_style"] = args.citation_style

    payload = validate(text, meta, args.min_words, args.max_words)
    if args.write_report:
        report = Path(args.write_report)
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    emit(payload, 0 if payload["status"] == "pass" else 1)


if __name__ == "__main__":
    main()
