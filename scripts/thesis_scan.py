#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thesis_scan.py — 中英文学术论文工作稿机械与 AI 味扫描（纯标准库）。
覆盖：半角标点、引文顺序（支持多章有序流，自动屏蔽公式/代码/表格/引用块/独立图注）、中英/中数盘古空格、
节奏指标、tell 严重度分级、数值口径、W08 名字复述功能、W09 逐篇罗列无对比与英文高频 AI 词。
用法：python3 thesis_scan.py file1.md [file2.md ...] [--lang zh|en] [--citation-style STYLE] [--profile light|strict]
"""
import argparse
import os
import re
import sys
from collections import Counter
from pathlib import Path

ALL = [
    "half", "citeorder", "cjkspace", "opener", "trans", "empty", "b2", "tail", "fakeverb", "slang",
    "bold", "bullet", "punct", "breath", "monotone", "numbers", "w08", "w09", "cite", "entell",
]
CN = {
    "half": "中文夹半角标点",
    "citeorder": "引文顺序断裂",
    "cjkspace": "中英/中数夹空格",
    "opener": "在…方面/层面起手",
    "trans": "机械过渡词",
    "empty": "空壳强调句",
    "b2": "B2翻案句式",
    "tail": "段末空洞拔高",
    "fakeverb": "万能假动词",
    "slang": "假口语过校正",
    "bold": "正文无意义加粗",
    "bullet": "正文列表堆砌",
    "punct": "逗号超载长句",
    "breath": "憋气句(无气口)",
    "monotone": "句长单调",
    "numbers": "数值措辞待核",
    "w08": "名字复述功能",
    "w09": "罗列无对比",
    "cite": "引文归因/体例待核",
    "entell": "英文AI-tell聚簇",
}
SINGLE = {"cjkspace", "opener", "trans", "empty", "b2", "tail", "w08", "w09", "cite"}
CLUSTER = {"fakeverb", "slang", "bold", "punct", "breath", "monotone", "entell"}
NUMERIC_STYLES = {"gbt7714_numeric", "ieee_numeric"}
AUTHOR_YEAR_STYLES = {"apa7", "author_year", "mla9"}
ALL_STYLES = ["gbt7714_numeric", "ieee_numeric", "apa7", "mla9", "chicago18", "author_year", "footnote"]

RE_HALF = re.compile(r"([一-鿿）》」』】])\s*([,;:])\s*([一-鿿（《「『【])")
RE_CJKSPACE = re.compile(r"(?:[一-鿿][ \t]+[A-Za-z0-9]|[A-Za-z0-9][ \t]+[一-鿿])")
RE_OPENER = re.compile(r"^(?:在[^，。；]{2,22}(?:方面|层面|角度|维度)|围绕[^，。；]{2,22}方面)[，,]")
RE_TRANS = re.compile(r"(?:^|[。；！？]\s*)(首先|其次|再次|最后|此外|另外|综上所述|总而言之|由此可见)[，,]")
RE_EMPTY = re.compile(r"(值得注意的是|需要指出的是|必须强调的是|显而易见|不难发现|毋庸置疑|众所周知)")
RE_B2 = re.compile(r"(不是[^，。；]{1,18}[，,]?而是|并非[^，。；]{1,18}[，,]?而是|看似[^，。；]{1,18}[，,]?实则)")
RE_TAIL = re.compile(
    r"(具有重要(?:的)?(?:(?:理论|科学|工程|现实|应用)(?:[与和及、](?:理论|科学|工程|现实|应用))*)?意义|"
    r"奠定(?:了)?坚实(?:的)?基础|填补(?:了)?[^，。；]{1,15}空白|开辟(?:了)?新(?:的)?路径|具有广阔(?:的)?应用前景)"
)
RE_FAKE = re.compile(r"(进行|实施|开展|完成)(?:了)?(?:系统性?|全面|深入|有效)?(?:的)?(梳理|分析|评估|评价|清洗|建模|对比|验证|探讨|研究|构建|提取)")
RE_SLANG = re.compile(r"(根子上|几道坎|兜住|筛下来|说白了|掰开揉碎|一刀切|硬凑)")
RE_BOLD = re.compile(r"(\*\*[^*]+\*\*|__[^_]+__)")
RE_BULLET = re.compile(r"^\s*(?:[-*+]\s+|[0-9]+[\.、]\s+)")
RE_CITE_VAGUE_ZH = re.compile(r"(?:大量|众多|诸多|相关|已有)(?:的)?(?:学者|研究|文献|工作)(?:表明|指出|认为|发现|证实|探讨了)[^。；\n]{0,40}(?<!\])。")
RE_NUMCLAIM = re.compile(r"(提高|提升|下降|降低|增加|减少)了?\s*\d+(?:\.\d+)?\s*%")
RE_SIG = re.compile(r"显著")
RE_TEST = re.compile(r"(检验|p\s*值|p\s*<|p\s*=|置信|方差|标准差|t\s*=|F\s*=|CI)", re.I)
RE_KEYWORDS_LINE = re.compile(r"^(?:关键词|关键字|Key\s*words?)\s*[：:]", re.I)

RE_W08_ZH_SAME = re.compile(
    r"([一-鿿]{2,6})(?:模块|单元|分支|层|机制|网络|组件|编码器|解码器)"
    r"(?:主要)?(?:用于|负责|旨在|用来)(?:进行|实现|完成|对[^，。；]{0,12})?\1"
)
RE_W08_ZH_SWAP = re.compile(
    r"([一-鿿]{2})([一-鿿]{2})(?:模块|单元|分支|层|机制|网络|组件)"
    r"(?:主要)?(?:用于|负责|旨在|用来)(?:进行|实现|完成|对[^，。；]{0,10})?\2[^，。；]{0,4}\1"
)
RE_W08_EN = re.compile(
    r"\b([a-z]{3,})\s+(extract(?:ion)?|detect(?:ion)?|fus(?:ion|e)|encod(?:ing|er)|decod(?:ing|er)|"
    r"align(?:ment)?|aggregat(?:ion|e)|predict(?:ion)?|classif(?:ication|ier))\s+"
    r"(?:module|block|layer|unit|branch)\s+(?:is\s+used\s+to\s+|aims\s+to\s+|is\s+designed\s+to\s+)?"
    r"(?:extract|detect|fuse|encode|decode|align|aggregate|predict|classif)[a-z]*\s+(?:the\s+)?\1\b",
    re.I,
)

RE_NUM_BRACKET = re.compile(r"\[(\d{1,3}(?:\s*[-–,]\s*\d{1,3})*)\]")
RE_AUTHOR_YEAR = re.compile(r"\([A-Z][A-Za-z\-]+(?:\s+(?:et\s+al\.|&\s+[A-Z][A-Za-z\-]+|and\s+[A-Z][A-Za-z\-]+))?,\s*(?:19|20)\d{2}[a-z]?\)")
RE_PAREN_CITE_MULTI = re.compile(r"\([^()\n]*(?:19|20)\d{2}[a-z]?[^()\n]*\)")

RE_EN = re.compile(
    r"\b(delve[sd]?|delving|underscore[sd]?|underscoring|pivotal|tapestry|multifaceted|"
    r"holistic|transformative|groundbreaking|leverage[sd]?|leveraging|foster[sd]?|fostering|"
    r"elucidate[sd]?|showcase[sd]?|showcasing|testament|realm|landscape|paramount|meticulous(?:ly)?|"
    r"intricate|bolster[sd]?|seamless(?:ly)?)\b",
    re.I,
)
RE_EN_B2 = re.compile(r"\b(not (?:just|only|merely) [^,.]{1,45},?\s*(?:but(?:\s+also)?|it is|it's)\s)", re.I)
RE_EN_EMPTY = re.compile(r"\b(it is worth noting that|it should be noted that|needless to say|as is well known)\b", re.I)
RE_EN_TRANS = re.compile(r"(?:^|[.!?]\s+)(First and foremost|Furthermore|Moreover|Additionally|In conclusion|In summary|Taken together),")
RE_EN_TAIL = re.compile(r"\b(pave[sd]?\s+the\s+way\s+for|fill[sd]?\s+a\s+critical\s+gap|serves?\s+as\s+a\s+testament\s+to|opens?\s+new\s+avenues\s+for)\b", re.I)

RE_CAPTION_ZH = re.compile(r"^(?:图|表)\s*\d+(?:[\.\-]\d+)*\s*(?:[:：]|\s+)\S.{0,220}$")
RE_CAPTION_ZH_BODY = re.compile(
    r"^(?:图|表)\s*\d+(?:[\.\-]\d+)*\s*(?:展示|给出|列出|对比|显示|统计|汇总|呈现|表明|反映|说明|比较|汇总|中|的|所示|与|和)"
)
RE_CAPTION_EN = re.compile(r"^(?:Figure|Table|Fig\.)\s*\d+(?:[\.\-]\d+)*\s*(?:[:\.]|\s+)\S.{0,320}$")
RE_CAPTION_EN_BODY = re.compile(
    r"^(?:Figure|Table|Fig\.)\s*\d+(?:[\.\-]\d+)*\s+"
    r"(?:shows?|presents?|lists?|compares?|illustrates?|summarizes?|reports?|demonstrates?|indicates?|depicts?|reveals?|plots?|displays?)\b",
    re.I,
)

PAUSE = "，、；：。！？"


def is_standalone_caption(s):
    if RE_CAPTION_ZH_BODY.match(s) or RE_CAPTION_EN_BODY.match(s):
        return False
    if RE_CAPTION_ZH.match(s):
        return not bool(re.search(r"[。！？].+", s))
    if RE_CAPTION_EN.match(s):
        return not bool(re.search(r"[.!?]\s+[A-Z]", s))
    return False


def is_non_prose_line(s):
    if not s:
        return True
    if s.startswith("#") or s.startswith("![") or s.startswith("|") or s.startswith(">"):
        return True
    if re.match(r"^\[\d+\]\s+", s) or re.match(r"^<!--.*-->$", s) or re.match(r"^[-*_]{3,}$", s):
        return True
    if RE_KEYWORDS_LINE.match(s) or is_standalone_caption(s):
        return True
    return False


def strip_math_and_code(line):
    s = re.sub(r"\$[^$\n]+\$", " MATH ", line)
    s = re.sub(r"`[^`\n]+`", " CODE ", s)
    s = re.sub(r"!\[[^\]]*\]\([^)]+\)", " IMG ", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"https?://\S+", " URL ", s)
    return s


def mask_for_cjkspace(line):
    s = re.sub(r"^\s*(?:[-*+]\s+|[0-9]+[\.、]\s+)", "", line)
    s = re.sub(r"\$[^$\n]+\$", "§", s)
    s = re.sub(r"`[^`\n]+`", "§", s)
    s = re.sub(r"!\[[^\]]*\]\([^)]+\)", "§", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"https?://\S+", "§", s)
    s = re.sub(r"\\cite[a-z]*\*?(?:\[[^\]]*\])?\{[^}]+\}", "§", s)
    s = re.sub(r"\[@[A-Za-z0-9_\-]+\]", "§", s)
    s = re.sub(r"\[\d{1,3}(?:\s*[-–,]\s*\d{1,3})*\]", "§", s)
    return s


def strip_protected(line):
    s = strip_math_and_code(line)
    s = re.sub(r"\\cite[a-z]*\*?(?:\[[^\]]*\])?\{[^}]+\}", " CITE ", s)
    s = re.sub(r"\[@[A-Za-z0-9_\-]+\]", " CITE ", s)
    s = re.sub(r"\[\d{1,3}(?:\s*[-–,]\s*\d{1,3})*\]", " CITE ", s)
    return s


def expand_citation_numbers(group_str):
    nums = []
    for part in group_str.split(","):
        part = part.strip()
        if not part:
            continue
        m_range = re.match(r"^(\d+)\s*[-–]\s*(\d+)$", part)
        if m_range:
            a, b = int(m_range.group(1)), int(m_range.group(2))
            if a <= b and (b - a) <= 50:
                nums.extend(range(a, b + 1))
            else:
                nums.extend([a, b])
        elif part.isdigit():
            nums.append(int(part))
    return nums


def strip_for_rhythm(line):
    s = re.sub(r"\\cite[a-z]*\*?(?:\[[^\]]*\])?\{[^}]+\}", "", line)
    s = re.sub(r"\[@[A-Za-z0-9_\-]+\]", "", s)
    s = re.sub(r"\[\d{1,3}(?:\s*[-–,]\s*\d{1,3})*\]", "", s)
    s = re.sub(r"\$[^$\n]+\$", "式", s)
    s = re.sub(r"`[^`\n]+`", "码", s)
    s = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"https?://\S+", "", s)
    return s


def sentences(clean, lang="zh"):
    if lang == "zh":
        return [s.strip() for s in re.split(r"[。！？]", clean) if s.strip()]
    return [s.strip() for s in re.split(r"[.!?]+(?:\s+|$)", clean) if s.strip()]


def zh_breath_len(text):
    """估算中文子句朗读气口长度：汉字计 1，每个英文词/数值记号折合 2 字，避免英文人名/模型名拉爆字数。"""
    norm = re.sub(r"[A-Za-z0-9][A-Za-z0-9._/%+\-]*", "英字", text)
    norm = re.sub(r"\s+", "", norm)
    return len(norm)


def line_hits(clean, masked_for_cite, raw_line, lang, citation_style):
    h = {}

    def add(k, v):
        h.setdefault(k, []).append(v)

    if lang == "zh":
        for m in RE_HALF.finditer(clean):
            add("half", m.group(0))
        for m in RE_CJKSPACE.finditer(mask_for_cjkspace(raw_line)):
            add("cjkspace", m.group(0))
        for rx, k in (
            (RE_OPENER, "opener"),
            (RE_TRANS, "trans"),
            (RE_EMPTY, "empty"),
            (RE_B2, "b2"),
            (RE_TAIL, "tail"),
            (RE_FAKE, "fakeverb"),
            (RE_SLANG, "slang"),
            (RE_CITE_VAGUE_ZH, "cite"),
            (RE_W08_ZH_SAME, "w08"),
            (RE_W08_ZH_SWAP, "w08"),
        ):
            for m in rx.finditer(clean):
                add(k, m.group(0))
        for m in RE_BOLD.finditer(clean):
            add("bold", m.group(0))
        m_nc = RE_NUMCLAIM.search(clean)
        if m_nc:
            add("numbers", "百分点vs百分比待核:" + m_nc.group(0))
        if RE_SIG.search(clean) and not RE_TEST.search(raw_line):
            add("numbers", "无检验措辞'显著'")
        for s in sentences(strip_for_rhythm(raw_line), "zh"):
            if len(s) >= 95 and s.count("，") >= 5:
                add("punct", f"len={len(s)},comma={s.count('，')}")
            runs = [zh_breath_len(r) for r in re.split(f"[{PAUSE}]", s) if r]
            if runs and max(runs) >= 40:
                add("breath", f"maxgap={max(runs)}")
    else:
        for m in RE_EN.finditer(clean):
            add("entell", m.group(0))
        for m in RE_EN_B2.finditer(clean):
            add("b2", m.group(0))
        for m in RE_EN_EMPTY.finditer(clean):
            add("empty", m.group(0))
        for m in RE_EN_TRANS.finditer(clean):
            add("trans", m.group(1))
        for m in RE_EN_TAIL.finditer(clean):
            add("tail", m.group(0))
        for m in RE_W08_EN.finditer(clean):
            add("w08", m.group(0))
        if "—" in clean:
            add("entell", "em-dash")
        for m in RE_BOLD.finditer(clean):
            add("bold", m.group(0))

    if citation_style in AUTHOR_YEAR_STYLES:
        if RE_NUM_BRACKET.search(masked_for_cite) and RE_AUTHOR_YEAR.search(masked_for_cite):
            add("cite", f"与 {citation_style} 混用数字编号引文")

    return h


def scan(path, lang="zh", citation_style=None, cite_state=None):
    if not citation_style:
        citation_style = "gbt7714_numeric" if lang == "zh" else "ieee_numeric"
    lines = Path_read(path)
    results, para_hits, para_start = [], [], 0
    para_raw = []
    in_code = in_math = False
    if cite_state is None:
        cite_seen, cite_expect = set(), 1
    else:
        cite_seen, cite_expect = cite_state["seen"], cite_state["expect"]
    cite_bad = []
    para_lens = []

    for idx, raw in enumerate(lines, 1):
        s = raw.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if s.startswith("$$"):
            in_math = not in_math
            continue
        if in_code or in_math or not s:
            if para_hits or para_raw:
                flush(results, para_hits, para_start, "".join(para_raw), lang)
                para_hits = []
                para_raw = []
            if not s:
                para_lens = []
            continue
        if is_non_prose_line(s):
            if para_hits or para_raw:
                flush(results, para_hits, para_start, "".join(para_raw), lang)
                para_hits = []
                para_raw = []
            continue
        if not para_raw:
            para_start = idx
        para_raw.append(s)
        masked_cite = strip_math_and_code(s)
        clean = strip_protected(s)
        if RE_BULLET.match(s):
            para_hits.append((idx, {"bullet": [s[:24]]}))
        h = line_hits(clean, masked_cite, s, lang, citation_style)
        if h:
            para_hits.append((idx, h))

        if citation_style in NUMERIC_STYLES:
            for m in RE_NUM_BRACKET.finditer(masked_cite):
                for n in expand_citation_numbers(m.group(1)):
                    if n not in cite_seen:
                        cite_seen.add(n)
                        if n != cite_expect:
                            cite_bad.append((idx, n, cite_expect))
                        cite_expect += 1

        if lang == "zh":
            sl = [len(x) for x in sentences(strip_for_rhythm(s), "zh")]
            para_lens += sl
            if len(para_lens) >= 3:
                a, b, c = para_lens[-3:]
                if max(a, b, c) - min(a, b, c) <= 3 and min(a, b, c) >= 12:
                    para_hits.append((idx, {"monotone": [f"{a}/{b}/{c}"]}))

    if para_hits or para_raw:
        flush(results, para_hits, para_start, "".join(para_raw), lang)
    for idx, n, e in cite_bad:
        results.append((idx, {"citeorder": [f"首现[{n}]期望[{e}]"]}, lines[idx - 1].strip()))
    if cite_state is not None:
        cite_state["expect"] = cite_expect
    results.sort(key=lambda r: r[0])
    return results


def flush(results, para_hits, start, raw="", lang="zh"):
    cnt = Counter()
    for _, h in para_hits:
        for k, v in h.items():
            cnt[k] += len(v)
    for idx, h in para_hits:
        keep = {}
        for k, v in h.items():
            if k in SINGLE or cnt.get(k, 0) >= 2 or k in ("half", "citeorder", "numbers", "bullet"):
                keep[k] = v
        if keep:
            results.append((idx, keep, ""))

    # 段级 W09：连续逐篇罗列无机制对比
    if lang == "zh":
        summaries = len(
            re.findall(
                r"[一-鿿A-Za-z·]{2,12}(?:等|和|与)?\s*(?:\[@[A-Za-z0-9_\-]+\]|\[\d+(?:[-–,]\d+)*\])\s*"
                r"(?:分析|提出|评估|对比|研究|设计|构建|发现|指出|采用|引入)",
                raw,
            )
        )
        if summaries >= 2 and not re.search(r"(但|而|相比|区别|局限|本文|我们|为此|据此|然而|不过)", raw):
            results.append((start, {"w09": [f"{summaries}处逐篇罗列无对比"]}, ""))
    else:
        summaries_en = len(
            re.findall(
                r"\b[A-Z][a-z]+(?:\s+et\s+al\.)?\s*(?:\[\d+(?:[-–,]\d+)*\]|\(\d{4}\)|\\cite[a-z]*\{[^}]+\})\s+"
                r"(?:proposed|introduced|analyzed|studied|evaluated|developed|designed|showed|found)\b",
                raw,
            )
        )
        if summaries_en >= 3 and not re.search(r"\b(however|whereas|in contrast|unlike|although|yet|nevertheless|limitations?)\b", raw, re.I):
            results.append((start, {"w09": [f"{summaries_en} paper-by-paper summaries without contrast"]}, ""))


def Path_read(p):
    with open(p, encoding="utf-8") as f:
        return f.readlines()


def resolve_fail_set(profile, lang, fail_on_arg):
    if fail_on_arg is not None:
        return {x.strip() for x in fail_on_arg.split(",") if x.strip()}
    if profile == "strict":
        base = {"half", "citeorder", "cjkspace", "opener", "trans", "empty", "b2", "tail", "w08", "w09", "cite"}
        if lang == "en":
            base.add("entell")
        return base
    return {"half", "citeorder", "cjkspace"}


def scan_many(files, lang="zh", citation_style=None):
    cite_state = {"seen": set(), "expect": 1}
    per_file = {}
    for p in files:
        per_file[str(p)] = scan(p, lang=lang, citation_style=citation_style, cite_state=cite_state)
    return per_file


def main():
    ap = argparse.ArgumentParser(description="Academic draft mechanical and AI-tell scanner.")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--lang", default="zh", choices=["zh", "en"])
    ap.add_argument("--citation-style", default=None, choices=ALL_STYLES)
    ap.add_argument("--profile", default="light", choices=["light", "strict"])
    ap.add_argument("--fail-on", default=None)
    a = ap.parse_args()
    cstyle = a.citation_style or ("gbt7714_numeric" if a.lang == "zh" else "ieee_numeric")
    fail = resolve_fail_set(a.profile, a.lang, a.fail_on)
    total, failed = Counter(), False

    for p in a.files:
        if not os.path.isfile(p):
            print("[ERROR] missing", p, file=sys.stderr)
            return 2

    per_file = scan_many(a.files, lang=a.lang, citation_style=cstyle)
    for p in a.files:
        print(f"=== {p} [lang={a.lang}, style={cstyle}, profile={a.profile}] ===")
        res = per_file.get(str(p), [])
        if not res:
            print("  (clean)")
        for idx, h, _ in res:
            for k, v in h.items():
                total[k] += len(v)
                tag = "硬闸" if k in fail else "提示"
                print(f"  [{CN.get(k, k)}·{tag}] L{idx}: {' | '.join(v)}")
                if k in fail:
                    failed = True
    print("---- 汇总 ----")
    for k in ALL:
        print(f"  {CN.get(k, k):<20} {total.get(k, 0)}")
    print(f"  硬闸({','.join(sorted(fail))}): {'不通过' if failed else '通过'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
