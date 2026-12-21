#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
thesis_scan.py — 中文学位论文工作稿机械与 AI 味特征扫描器（纯标准库）。

用法：
  python3 scripts/thesis_scan.py <章节文件.md> [--fail-on half]
"""

import argparse
import os
import re
import sys

ALL_CHECKS = [
    "half",
    "opener",
    "trans",
    "empty",
    "b2",
    "tail",
    "fakeverb",
    "slang",
    "bold",
    "bullet",
    "punct",
    "cite",
]

CN_NAMES = {
    "half": "中文夹半角标点(硬闸)",
    "opener": "在...方面/层面起手",
    "trans": "机械过渡词",
    "empty": "空壳强调句",
    "b2": "B2翻案句式",
    "tail": "段末空洞拔高",
    "fakeverb": "万能假动词组合",
    "slang": "假口语过校正词",
    "bold": "正文无意义加粗",
    "bullet": "正文列表堆砌",
    "punct": "超长多逗号复合句",
    "cite": "凭空归因缺引文",
}

RE_HALF = re.compile(r"([\u4e00-\u9fff）\》\」\』\】])\s*([,;:])\s*([\u4e00-\u9fff（\《\「\『\【])")
RE_OPENER = re.compile(r"^(?:在[^，。；]{2,22}(?:方面|层面|角度|维度)|围绕[^，。；]{2,22}方面)[，,]")
RE_TRANS = re.compile(r"(?:^|[。；！？]\s*)(首先|其次|再次|最后|此外|另外|综上所述|总而言之|由此可见)[，,]")
RE_EMPTY = re.compile(r"(值得注意的是|需要指出的是|必须强调的是|显而易见|不难发现|毋庸置疑|众所周知)")
RE_B2 = re.compile(r"(不是[^，。；]{1,18}[，,]?而是|并非[^，。；]{1,18}[，,]?而是|看似[^，。；]{1,18}[，,]?实则)")
RE_TAIL = re.compile(r"(具有重要(?:的)?(?:理论|科学|工程|现实|应用)?意义|奠定(?:了)?坚实(?:的)?基础|填补(?:了)?[^，。；]{1,15}空白|开辟(?:了)?新(?:的)?路径|具有广阔(?:的)?应用前景)")
RE_FAKEVERB = re.compile(r"(进行|实施|开展|完成)(?:了)?(?:系统性?|全面|深入|有效)?(?:的)?(梳理|分析|评估|评价|清洗|建模|对比|验证|探讨|研究|构建|提取)")
RE_SLANG = re.compile(r"(根子上|几道坎|兜住|筛下来|说白了|掰开揉碎|一刀切|硬凑)")
RE_BOLD = re.compile(r"(\*\*[^*]+\*\*|__[^_]+__)")
RE_BULLET = re.compile(r"^\s*(?:[-*+]\s+|[0-9]+[\.、]\s+)")
RE_UNSUPPORTED_CITE = re.compile(r"(?:大量|众多|诸多|相关|已有)(?:的)?(?:学者|研究|文献|工作)(?:表明|指出|认为|发现|证实|探讨了)[^。；\n]{0,40}(?<!\])。")


def strip_protected(line: str) -> str:
    s = re.sub(r"\$[^$\n]+\$", " MATH ", line)
    s = re.sub(r"`[^`\n]+`", " CODE ", s)
    s = re.sub(r"!\[[^\]]*\]\([^)]+\)", " IMG ", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"https?://\S+", " URL ", s)
    return s


def scan_file(path: str, checks: list):
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    in_code = False
    in_math = False
    results = []

    for idx, raw_line in enumerate(lines, start=1):
        stripped = raw_line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if stripped.startswith("$$"):
            in_math = not in_math
            continue
        if in_code or in_math or not stripped:
            continue
        if stripped.startswith("#") or stripped.startswith("!["):
            continue
        if re.match(r"^(图|表|Figure|Table)\s*\d+", stripped):
            continue
        if re.match(r"^\[\d+\]\s+", stripped):
            continue

        clean = strip_protected(stripped)
        hits = {}

        if "half" in checks:
            m = RE_HALF.findall(clean)
            if m:
                hits["half"] = ["".join(x) for x in m]

        if "opener" in checks:
            m = RE_OPENER.findall(clean)
            if m:
                hits["opener"] = m

        if "trans" in checks:
            m = RE_TRANS.findall(clean)
            if m:
                hits["trans"] = m

        if "empty" in checks:
            m = RE_EMPTY.findall(clean)
            if m:
                hits["empty"] = m

        if "b2" in checks:
            m = RE_B2.findall(clean)
            if m:
                hits["b2"] = m

        if "tail" in checks:
            m = RE_TAIL.findall(clean)
            if m:
                hits["tail"] = m

        if "fakeverb" in checks:
            m = RE_FAKEVERB.findall(clean)
            if m:
                hits["fakeverb"] = ["".join(x) for x in m]

        if "slang" in checks:
            m = RE_SLANG.findall(clean)
            if m:
                hits["slang"] = m

        if "bold" in checks:
            m = RE_BOLD.findall(clean)
            if m:
                hits["bold"] = m

        if "bullet" in checks:
            if RE_BULLET.match(stripped):
                hits["bullet"] = [stripped[:24]]

        if "punct" in checks:
            sentences = re.split(r"[。！？]", clean)
            long_s = []
            for s in sentences:
                s_t = s.strip()
                if len(s_t) >= 95 and s_t.count("，") >= 5:
                    long_s.append(f"len={len(s_t)},comma={s_t.count('，')}:{s_t[:26]}...")
            if long_s:
                hits["punct"] = long_s

        if "cite" in checks:
            m = RE_UNSUPPORTED_CITE.findall(clean)
            if m:
                hits["cite"] = [x[:32] for x in m]

        if hits:
            results.append((idx, hits, stripped))

    return results


def main():
    parser = argparse.ArgumentParser(description="中文学位论文工作稿机械与 AI 味特征扫描器")
    parser.add_argument("files", nargs="+", help="待扫描的 Markdown 文件")
    parser.add_argument("--fail-on", default="half", help="触发非零退出码的硬闸项，逗号分隔（默认 half）")
    args = parser.parse_args()

    fail_on = {x.strip() for x in args.fail_on.split(",") if x.strip()}
    total = {k: 0 for k in ALL_CHECKS}
    failed = False

    for path in args.files:
        if not os.path.isfile(path):
            print(f"[ERROR] File not found: {path}", file=sys.stderr)
            return 2
        print(f"=== {path} ===")
        res = scan_file(path, ALL_CHECKS)
        if not res:
            print("  (clean)")
            continue
        for lineno, hits, raw in res:
            for k, frags in hits.items():
                total[k] += len(frags)
                tag = "硬闸" if k in fail_on else "提示"
                print(f"  [{CN_NAMES[k]}·{tag}] L{lineno}: {' | '.join(frags)}")
                if k in fail_on:
                    failed = True

    print("---- 扫描汇总 ----")
    for k in ALL_CHECKS:
        print(f"  {CN_NAMES[k]:<22} {total[k]} 处")
    print(f"  硬闸判定 ({','.join(sorted(fail_on)) or '无'}): {'不通过(exit 1)' if failed else '通过(exit 0)'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
