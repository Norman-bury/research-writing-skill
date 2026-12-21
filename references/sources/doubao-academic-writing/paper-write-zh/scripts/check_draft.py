#!/usr/bin/env python3
"""写作阶段门卫：校验中文论文正文的确定性形态风险。

搬运自旧 check_paper_draft.py，改为从 meta.json 读取 mode/discipline_branch/
citation_style，并新增字数区间硬门禁。本脚本不判断学术质量与论证对错，只做
可确定性判定的形态检查：字数、文内引用与参考文献匹配、标题层级、禁用标记、
AI 腔、学科结构弱校验、Final 模式残留。

失败打印可执行修复指令。exit code: 0 通过 / 1 阻断 / 2 环境或参数错误。
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


# 高 AI 味模板词，命中只告警不阻断（正文可能合理使用少量）。
TEMPLATE_TERMS = (
    "首先",
    "其次",
    "最后",
    "第一",
    "第二",
    "第三",
    "此外",
    "总之",
    "综上所述",
    "值得注意的是",
    "需要指出的是",
    "具有重要意义",
)

# AI 提示词与过程说明残留，命中即阻断：正文不该出现这些痕迹。
AI_RESIDUES = (
    "部分内容由豆包生成",
    "由豆包生成",
    "内容由 AI 生成",
    "内容由AI生成",
    "请用户",
    "用户应",
    "待用户替换",
    "提示词",
    "下面我将",
    "本段将",
)

# Final 模式禁止残留的占位与模拟数据标记。
FINAL_FORBIDDEN = (
    "待补",
    "待核验",
    "TBD",
    "TODO",
    "mock",
    "模拟数据",
    "replace before submission",
    "PLANNING DATA",
)

# 各学科分支的典型材料/论证标记，用于弱校验是否套错结构。
BRANCH_MARKERS = {
    "technical": ("方法", "实验", "数据集", "指标", "模型", "算法"),
    "medical": ("伦理", "知情同意", "注册", "样本", "统计", "P值", "置信区间"),
    "law": ("法条", "司法解释", "裁判", "判决", "规范", "制度", "案例"),
    "hss_empirical": ("变量", "数据", "问卷", "访谈", "案例", "假设", "样本"),
    "hss_humanities": ("中心论点", "概念", "理论视角", "史料", "文本", "材料", "分论点"),
    "review": ("检索", "主题", "争议", "研究不足", "未来方向", "综述"),
}


def emit(payload: dict[str, Any], exit_code: int = 0) -> None:
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    raise SystemExit(exit_code)


def load_json_optional(path: str | None) -> dict[str, Any]:
    """读取可选 JSON；缺失或非法时返回空 dict，不阻断（字段有默认值）。"""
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


def norm(value: Any) -> str:
    if isinstance(value, bool):
        return "yes" if value else "no"
    return str(value).strip().lower()


def count_occurrences(text: str, needles: tuple[str, ...]) -> dict[str, int]:
    return {needle: text.count(needle) for needle in needles if text.count(needle)}


def split_references(text: str) -> tuple[str, str]:
    """按参考文献标题把正文与参考文献段分开，便于分别检查引用。"""
    match = re.search(r"(?m)^#{1,3}\s*(参考文献|References)\s*$", text)
    if not match:
        return text, ""
    return text[: match.start()], text[match.start() :]


def has_in_text_citation(body: str, citation_style: str) -> bool:
    """检测正文是否含文内引用标识，按体例放宽匹配模式。"""
    patterns = [
        r"\[\d+(?:[-,，]\s*\d+)*\]",
        r"（[^（）]{1,30}，?\s*(?:19|20)\d{2}[a-z]?）",
        r"\([^()]{1,40},?\s*(?:19|20)\d{2}[a-z]?\)",
        r"[①②③④⑤⑥⑦⑧⑨⑩]",
    ]
    if citation_style == "footnote":
        patterns.append(r"注释|脚注")
    return any(re.search(pattern, body) for pattern in patterns)


def has_markdown_table(text: str) -> bool:
    return bool(re.search(r"(?m)^\|.+\|\s*$", text) and re.search(r"(?m)^\|?\s*[-:]+", text))


def find_bad_figure_placeholders(text: str) -> list[str]:
    """图占位必须含"内容要求"，否则视为不合格占位。"""
    bad: list[str] = []
    for line in text.splitlines():
        if re.search(r"图\s*\d", line) and "待绘制" in line and "内容要求" not in line:
            bad.append(line.strip())
    return bad


def emoji_count(text: str) -> int:
    count = 0
    for ch in text:
        code = ord(ch)
        if (
            0x1F300 <= code <= 0x1FAFF
            or 0x2600 <= code <= 0x27BF
            or 0xFE00 <= code <= 0xFE0F
        ):
            count += 1
    return count


def markdown_italic_matches(text: str) -> list[str]:
    pattern = re.compile(r"(?<![\\\w])_([^_\n]{1,80})_(?!\w)")
    matches: list[str] = []
    for match in pattern.finditer(text):
        inner = match.group(1).strip()
        if inner and not inner.startswith(("{", "}")):
            matches.append(match.group(0))
    return matches


def count_chinese(text: str) -> int:
    """统计中文字符数，作为正文篇幅的主口径（不含标点、空白、Markdown符号）。"""
    return len(re.findall(r"[\u4e00-\u9fff]", text))


def find_deep_headings(text: str) -> list[str]:
    """检出第四层及以上标题（#### 起），学术正文标题层级不应超过三层。"""
    deep: list[str] = []
    for line in text.splitlines():
        if re.match(r"^#{4,}\s+", line.strip()):
            deep.append(line.strip())
    return deep


def check_branch(text: str, branch: str, mode: str) -> tuple[list[str], list[str], dict[str, Any]]:
    """按学科分支做结构弱校验，返回 (阻断项, 告警项, 指标)。"""
    failures: list[str] = []
    warnings: list[str] = []
    metrics: dict[str, Any] = {}
    markers = BRANCH_MARKERS.get(branch, ())
    metrics["branch_marker_hits"] = [marker for marker in markers if marker in text]

    if branch == "law":
        suspicious_cases = re.findall(r"（\d{4}）[^，。\n]{0,30}号", text)
        law_articles = re.findall(r"第\s*\d+\s*条", text)
        metrics["case_number_like"] = suspicious_cases[:10]
        metrics["law_article_like"] = law_articles[:10]
        if (suspicious_cases or law_articles) and not re.search(
            r"来源|出处|裁判文书|法宝|威科|用户提供|已核验", text
        ):
            failures.append("法学正文出现法条或案号形态，但未见来源/出处/已核验说明。")

    if branch == "medical":
        if "伦理" in text and re.search(r"批准号|审批号|注册号", text) and "待补" not in text and "用户提供" not in text:
            warnings.append("医学正文含伦理或注册编号类表述，请确认来自用户材料或真实来源。")
        if "P=0.000" in text:
            failures.append("医学统计写法不得使用 P=0.000，应改为 P<0.001。")

    if branch == "technical":
        if mode == "draft" and "PLANNING DATA" in text and re.search(
            r"实验结果表明|结果验证了|显著优于|充分证明|全面验证", text
        ):
            failures.append("Draft Mode 中 PLANNING DATA 附近不得写成真实实验结论。")

    if branch in {"hss_empirical", "hss_humanities", "review"} and not metrics["branch_marker_hits"]:
        warnings.append(f"{branch} 分支未命中典型材料/论证标记，请人工确认没有套成通用论文。")

    return failures, warnings, metrics


def validate(text: str, meta: dict[str, Any], min_chars: int, max_chars: int) -> dict[str, Any]:
    failures: list[str] = []
    warnings: list[str] = []
    body, references = split_references(text)
    branch = norm(meta.get("discipline_branch", "technical")) or "technical"
    mode = norm(meta.get("mode", "draft")) or "draft"
    citation_style = norm(meta.get("citation_style", "gbt7714_numeric")) or "gbt7714_numeric"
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

    # 字数硬门禁（新增）：低于下限视为未完成，高于上限提示精简。
    char_count = count_chinese(text)
    if char_count < min_chars:
        failures.append(
            f"正文中文字数 {char_count}，低于下限 {min_chars}；还需补 {min_chars - char_count} 字，"
            f"补充实质内容而非凑字"
        )
    if char_count > max_chars:
        failures.append(
            f"正文中文字数 {char_count}，超过上限 {max_chars}；需删 {char_count - max_chars} 字，"
            f"优先删冗余举例与重复表述"
        )

    # 标题层级：不超过三层。
    deep_headings = find_deep_headings(text)
    if deep_headings:
        failures.append(f"正文含第四层及以上标题，应压到三层内：{deep_headings[:5]}")

    markdown_counts = {
        "double_star": text.count("**"),
        "double_underscore": text.count("__"),
        "single_underscore_italic": len(markdown_italic_matches(text)),
        "emoji": emoji_count(text),
        "html_sub": len(re.findall(r"</?sub>", text, flags=re.I)),
        "html_sup": len(re.findall(r"</?sup>", text, flags=re.I)),
    }
    if markdown_counts["double_star"]:
        failures.append("正文残留 Markdown 加粗标记 **，请删除。")
    if markdown_counts["double_underscore"]:
        failures.append("正文残留 Markdown 加粗标记 __，请删除。")
    if markdown_counts["single_underscore_italic"]:
        failures.append("正文残留 Markdown 斜体标记 _..._，请删除。")
    if markdown_counts["emoji"]:
        failures.append("正文残留 emoji，请删除。")
    if markdown_counts["html_sub"] or markdown_counts["html_sup"]:
        failures.append("正文残留 HTML 上下标标签，请改用正常字符或公式。")

    template_counts = count_occurrences(body, TEMPLATE_TERMS)
    if template_counts:
        warnings.append(f"正文命中高 AI 味模板词：{template_counts}")

    ai_residue_counts = count_occurrences(text, AI_RESIDUES)
    if ai_residue_counts:
        failures.append(f"正文残留 AI 提示词或过程说明：{ai_residue_counts}")

    # 引用与参考文献匹配（仅在需要引用时强制）。
    if needs_citation:
        if references:
            if not has_in_text_citation(body, citation_style):
                failures.append("存在参考文献章节，但正文未检测到文内引用标识；文献性判断必须文内引用。")
        elif re.search(r"\[\d+\]", body):
            failures.append("正文有文内引用编号，但缺少参考文献章节。")
        elif not has_in_text_citation(body, citation_style):
            warnings.append("需要引用的任务未检测到文内引用；确认文献性判断是否已标注来源。")

    if mode == "final":
        final_hits = count_occurrences(text, FINAL_FORBIDDEN)
        if final_hits:
            failures.append(f"Final 模式不得保留待补、待核验或模拟数据残留：{final_hits}")
    if mode == "draft" and "PLANNING DATA" in text and "replace before submission" not in text:
        failures.append("Draft 模式使用 PLANNING DATA 时必须写明 replace before submission。")

    bad_figures = find_bad_figure_placeholders(text)
    if bad_figures:
        failures.append(f"图占位缺少内容要求：{bad_figures[:5]}")

    numbered_tables = re.findall(r"表\s*\d+(?:[-－]\d+)?", text)
    if numbered_tables and not has_markdown_table(text):
        warnings.append("正文提到表编号，但未检测到 Markdown 表格；若表格在飞书生成，交付阶段读回确认。")

    branch_failures, branch_warnings, branch_metrics = check_branch(text, branch, mode)
    failures.extend(branch_failures)
    warnings.extend(branch_warnings)

    result = {
        "mode": mode,
        "discipline_branch": branch,
        "citation_style": citation_style,
        "char_count": char_count,
        "has_references_section": bool(references),
        "has_in_text_citation": has_in_text_citation(body, citation_style),
        "deep_headings": deep_headings[:10],
        "markdown_counts": markdown_counts,
        "template_counts": template_counts,
        "ai_residue_counts": ai_residue_counts,
        "numbered_tables": numbered_tables[:20],
        "bad_figure_placeholders": bad_figures[:20],
        "branch_metrics": branch_metrics,
    }
    payload = {
        "status": "pass" if not failures else "fail",
        "stage": "write",
        "failures": failures,
        "warnings": warnings,
        "result": result,
    }
    if failures:
        payload["fix"] = "按 failures 修正 .workflow/paper_draft.md，再重跑 make write。"
    return payload


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="正文 Markdown 文件")
    parser.add_argument("--meta", default=None, help="meta.json 路径")
    parser.add_argument("--discipline-branch", default=None)
    parser.add_argument("--mode", default=None, choices=("draft", "final"))
    parser.add_argument("--citation-style", default=None)
    parser.add_argument("--min-chars", type=int, default=800, help="正文中文字数下限")
    parser.add_argument("--max-chars", type=int, default=20000, help="正文中文字数上限")
    parser.add_argument("--write-report", default=None)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    text = Path(args.input).read_text(encoding="utf-8-sig")
    meta = load_json_optional(args.meta)
    # 命令行覆盖 meta 字段，便于局部任务临时指定。
    if args.discipline_branch:
        meta["discipline_branch"] = args.discipline_branch
    if args.mode:
        meta["mode"] = args.mode
    if args.citation_style:
        meta["citation_style"] = args.citation_style

    payload = validate(text, meta, args.min_chars, args.max_chars)
    if args.write_report:
        report = Path(args.write_report)
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    emit(payload, 0 if payload["status"] == "pass" else 1)


if __name__ == "__main__":
    main()
