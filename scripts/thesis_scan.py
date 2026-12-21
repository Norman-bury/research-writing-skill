#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""thesis_scan.py v2 — 中文/英文学位论文工作稿机械与 AI 味扫描（纯标准库）。
v2 新增：节奏四指标（憋气句/单调句长/逗号超载/段末拔高）、tell 严重度分级（单见即改 vs 聚簇）、
数值措辞（百分点vs百分比/无检验显著/摘要新数字）、W08名字复述/W09罗列无对比、引文顺序硬闸、英文 tell 库。
硬闸默认 half,citeorder；其余为提示。机器粗筛 + 人念终审；命中不推向口语化。
用法：python3 thesis_scan.py file.md [--lang zh|en] [--fail-on half,citeorder]
"""
import argparse, os, re, sys
from collections import Counter

ALL = ["half", "citeorder", "opener", "trans", "empty", "b2", "tail", "fakeverb", "slang",
       "bold", "bullet", "punct", "breath", "monotone", "numbers", "w08", "w09", "cite", "entell"]
CN = {"half": "中文夹半角标点(硬闸)", "citeorder": "引文顺序断裂(硬闸)", "opener": "在…方面/层面起手",
      "trans": "机械过渡词", "empty": "空壳强调句", "b2": "B2翻案句式", "tail": "段末空洞拔高",
      "fakeverb": "万能假动词", "slang": "假口语过校正", "bold": "正文无意义加粗", "bullet": "正文列表堆砌",
      "punct": "逗号超载长句", "breath": "憋气句(无气口)", "monotone": "句长单调", "numbers": "数值措辞待核",
      "w08": "名字复述功能", "w09": "罗列无对比", "cite": "凭空归因缺引文", "entell": "英文AI-tell聚簇"}
SINGLE = {"opener", "trans", "empty", "b2", "tail", "w08", "w09", "cite"}  # 单见即改
CLUSTER = {"fakeverb", "slang", "bold", "punct", "breath", "monotone", "entell"}  # 同段>=2才报

RE_HALF = re.compile(r"([一-鿿）》」』】])\s*([,;:])\s*([一-鿿（《「『【])")
RE_OPENER = re.compile(r"^(?:在[^，。；]{2,22}(?:方面|层面|角度|维度)|围绕[^，。；]{2,22}方面)[，,]")
RE_TRANS = re.compile(r"(?:^|[。；！？]\s*)(首先|其次|再次|最后|此外|另外|综上所述|总而言之|由此可见)[，,]")
RE_EMPTY = re.compile(r"(值得注意的是|需要指出的是|必须强调的是|显而易见|不难发现|毋庸置疑|众所周知)")
RE_B2 = re.compile(r"(不是[^，。；]{1,18}[，,]?而是|并非[^，。；]{1,18}[，,]?而是|看似[^，。；]{1,18}[，,]?实则)")
RE_TAIL = re.compile(r"(具有重要(?:的)?(?:理论|科学|工程|现实|应用)?意义|奠定(?:了)?坚实(?:的)?基础|填补(?:了)?[^，。；]{1,15}空白|开辟(?:了)?新(?:的)?路径|具有广阔(?:的)?应用前景)")
RE_FAKE = re.compile(r"(进行|实施|开展|完成)(?:了)?(?:系统性?|全面|深入|有效)?(?:的)?(梳理|分析|评估|评价|清洗|建模|对比|验证|探讨|研究|构建|提取)")
RE_SLANG = re.compile(r"(根子上|几道坎|兜住|筛下来|说白了|掰开揉碎|一刀切|硬凑)")
RE_BOLD = re.compile(r"(\*\*[^*]+\*\*|__[^_]+__)")
RE_BULLET = re.compile(r"^\s*(?:[-*+]\s+|[0-9]+[\.、]\s+)")
RE_CITE = re.compile(r"(?:大量|众多|诸多|相关|已有)(?:的)?(?:学者|研究|文献|工作)(?:表明|指出|认为|发现|证实|探讨了)[^。；\n]{0,40}(?<!\])。")
RE_NUMCLAIM = re.compile(r"(提高|提升|下降|降低|增加|减少)了?\s*\d+(?:\.\d+)?\s*%")
RE_SIG = re.compile(r"显著")
RE_TEST = re.compile(r"(检验|p\s*值|p\s*<|置信|方差|标准差|t\s*=|F\s*=)")
RE_NUM = re.compile(r"\[(\d{1,3})(?:[-–,]\d{1,3})*\]")
RE_EN = re.compile(r"\b(delve|underscore[sd]?|pivotal|tapestry|multifaceted|holistic|transformative|groundbreaking|leverage[sd]?|foster[sd]?|elucidate|showcase[sd]?|testament|realm|landscape)\b", re.I)
RE_EN_B2 = re.compile(r"\b(not (just|only|merely) [^,.]{1,40},? (but|it is|it's) )", re.I)
PAUSE = "，、；：。！？"


def strip_protected(line):
    s = re.sub(r"\$[^$\n]+\$", " MATH ", line)
    s = re.sub(r"`[^`\n]+`", " CODE ", s)
    s = re.sub(r"!\[[^\]]*\]\([^)]+\)", " IMG ", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"https?://\S+", " URL ", s)
    s = re.sub(r"\[@[A-Za-z0-9_\-]+\]", " CITE ", s)
    s = re.sub(r"\[\d{1,3}(?:[-–,]\d{1,3})*\]", " CITE ", s)
    return s


def sentences(clean):
    return [s.strip() for s in re.split(r"[。！？]", clean) if s.strip()]


def line_hits(clean, lang):
    h = {}
    def add(k, v):
        h.setdefault(k, []).append(v)
    if lang == "zh":
        for m in RE_HALF.finditer(clean):
            add("half", m.group(0))
        for rx, k in ((RE_OPENER, "opener"), (RE_TRANS, "trans"), (RE_EMPTY, "empty"), (RE_B2, "b2"),
                      (RE_TAIL, "tail"), (RE_FAKE, "fakeverb"), (RE_SLANG, "slang"), (RE_CITE, "cite")):
            for m in rx.finditer(clean):
                add(k, m.group(0))
        for m in RE_BOLD.finditer(clean):
            add("bold", m.group(0))
        if RE_NUMCLAIM.search(clean):
            add("numbers", "百分点vs百分比待核:" + RE_NUMCLAIM.search(clean).group(0))
        if RE_SIG.search(clean) and not RE_TEST.search(clean):
            add("numbers", "无检验措辞'显著'")
        for s in sentences(clean):
            if len(s) >= 95 and s.count("，") >= 5:
                add("punct", f"len={len(s)},comma={s.count('，')}")
            runs = [len(r) for r in re.split(f"[{PAUSE}]", s) if r]
            if runs and max(runs) >= 40:
                add("breath", f"maxgap={max(runs)}")
    else:
        for m in RE_EN.finditer(clean):
            add("entell", m.group(0))
        for m in RE_EN_B2.finditer(clean):
            add("b2", m.group(0))
        if "—" in clean:
            add("entell", "em-dash")
    return h


def scan(path, lang):
    lines = Path_read(path)
    results, para_hits, para_start = [], [], 0
    para_raw = []
    in_code = in_math = False
    cite_seen, cite_expect, cite_bad = set(), 1, []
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
                flush(results, para_hits, para_start, "".join(para_raw))
                para_hits = []
                para_raw = []
            if not s:
                para_lens = []
            continue
        if s.startswith("#") or s.startswith("![") or re.match(r"^(图|表|Figure|Table)\s*\d+", s) or re.match(r"^\[\d+\]\s+", s):
            continue
        if not para_hits:
            para_start = idx
        para_raw.append(s)
        clean = strip_protected(s)
        if RE_BULLET.match(s):
            para_hits.append((idx, {"bullet": [s[:24]]}))
        h = line_hits(clean, lang)
        if h:
            para_hits.append((idx, h))
        for m in RE_NUM.finditer(s):
            for n in map(int, re.findall(r"\d+", m.group(0))):
                if n not in cite_seen:
                    cite_seen.add(n)
                    if n != cite_expect:
                        cite_bad.append((idx, n, cite_expect))
                    cite_expect += 1
        sl = [len(x) for x in sentences(clean)]
        para_lens += sl
        if len(para_lens) >= 3:
            a, b, c = para_lens[-3:]
            if max(a, b, c) - min(a, b, c) <= 3 and min(a, b, c) >= 12:
                para_hits.append((idx, {"monotone": [f"{a}/{b}/{c}"]}))
        # W08 名字复述 / W09 罗列无对比（段级，flush 时判）
    if para_hits or para_raw:
        flush(results, para_hits, para_start, "".join(para_raw))
    for idx, n, e in cite_bad:
        results.append((idx, {"citeorder": [f"首现[{n}]期望[{e}]"]}, lines[idx - 1].strip()))
    results.sort(key=lambda r: r[0])
    return results


def flush(results, para_hits, start, raw=""):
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
    # 段级 W09：仅当≥2处"作者+引用+研究动词"的逐篇罗列且无机制对比/本文立场时才报；
    # 同功能来源合并挂引（如干扰来源一组引用）不算罗列。
    text = raw
    summaries = len(re.findall(
        r"[一-鿿A-Za-z·]{2,12}(?:等|和|与)?\s*(?:\[@[A-Za-z0-9_\-]+\]|\[\d+(?:[-–,]\d+)*\])\s*(?:分析|提出|评估|对比|研究|设计|构建|发现|指出|采用|引入)",
        text))
    if summaries >= 2 and not re.search(r"(但|而|相比|区别|局限|本文|我们|为此|据此)", text):
        results.append((start, {"w09": [f"{summaries}处逐篇罗列无对比"]}, ""))


def Path_read(p):
    with open(p, encoding="utf-8") as f:
        return f.readlines()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--lang", default="zh", choices=["zh", "en"])
    ap.add_argument("--fail-on", default="half,citeorder")
    a = ap.parse_args()
    fail = {x.strip() for x in a.fail_on.split(",") if x.strip()}
    total, failed = Counter(), False
    for p in a.files:
        if not os.path.isfile(p):
            print("[ERROR] missing", p, file=sys.stderr)
            return 2
        print(f"=== {p} [lang={a.lang}] ===")
        res = scan(p, a.lang)
        if not res:
            print("  (clean)")
        for idx, h, raw in res:
            for k, v in h.items():
                total[k] += len(v)
                tag = "硬闸" if k in fail else "提示"
                print(f"  [{CN.get(k,k)}·{tag}] L{idx}: {' | '.join(v)}")
                if k in fail:
                    failed = True
    print("---- 汇总 ----")
    for k in ALL:
        print(f"  {CN.get(k,k):<20} {total.get(k,0)}")
    print(f"  硬闸({','.join(sorted(fail))}): {'不通过' if failed else '通过'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
