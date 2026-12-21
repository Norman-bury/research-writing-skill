#!/usr/bin/env python3
"""cite_number.py — 引文顺序编号结构性根治（支持 GB/T 7714 与 IEEE）。
起草期正文用稳定键 [@key]（对应 <PROJECT>/.paper/refs.json）；
定稿时按正文首次出现顺序赋 [1]…[n] 并生成参考文献表；
--check 只校验（key 是否在 refs.json 中存在、已有数字编号是否按首次出现递增，自动屏蔽数学公式与代码块）。
用法：
  python3 cite_number.py draft.md --refs .paper/refs.json --style gbt7714|ieee --out numbered.md --bib refs.md
  python3 cite_number.py draft.md [--refs .paper/refs.json] --check
"""
import argparse
import json
import re
import sys
from pathlib import Path

KEY = re.compile(r"\[@([A-Za-z0-9_\-]+)\]")
NUM = re.compile(r"\[(\d{1,3}(?:\s*[-–,]\s*\d{1,3})*)\]")


def mask_non_prose(text):
    out = []
    in_code = in_math = False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if s.startswith("$$"):
            in_math = not in_math
            continue
        if in_code or in_math or re.match(r"^\[\d+\]\s+", s):
            continue
        s = re.sub(r"\$[^$\n]+\$", " MATH ", line)
        s = re.sub(r"`[^`\n]+`", " CODE ", s)
        s = re.sub(r"!\[[^\]]*\]\([^)]+\)", " IMG ", s)
        s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
        out.append(s)
    return "\n".join(out)


def expand_nums(group_str):
    nums = []
    for part in group_str.split(","):
        part = part.strip()
        if not part:
            continue
        m = re.match(r"^(\d+)\s*[-–]\s*(\d+)$", part)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            nums.extend(range(a, b + 1) if a <= b and b - a <= 50 else [a, b])
        elif part.isdigit():
            nums.append(int(part))
    return nums


def discover_refs(file_path, explicit_refs=None):
    if explicit_refs:
        return Path(explicit_refs)
    p = Path(file_path).resolve()
    for anc in (p.parent, *p.parents[:4]):
        cand = anc / ".paper" / "refs.json"
        if cand.exists():
            return cand
    cwd_cand = Path.cwd() / ".paper" / "refs.json"
    return cwd_cand if cwd_cand.exists() else None


def load_refs(p):
    if not p or not Path(p).exists():
        return {}
    return json.loads(Path(p).read_text(encoding="utf-8"))


def first_appearance_order(text):
    seen, order = set(), []
    for m in KEY.finditer(mask_non_prose(text)):
        k = m.group(1)
        if k not in seen:
            seen.add(k)
            order.append(k)
    return order


def check(text, refs):
    problems = []
    keys = first_appearance_order(text)
    if keys and not refs:
        problems.append("正文包含 [@key] 但未找到项目 .paper/refs.json")
    else:
        for k in keys:
            if k not in refs:
                problems.append(f"未知引文 key: @{k}")
    seen, expect = set(), 1
    for m in NUM.finditer(mask_non_prose(text)):
        for n in expand_nums(m.group(1)):
            if n not in seen:
                seen.add(n)
                if n != expect:
                    problems.append(f"编号顺序断裂: 首次出现 [{n}]，期望 [{expect}]")
                expect += 1
    return problems


def number(text, refs, style="gbt7714"):
    order = first_appearance_order(text)
    missing = [k for k in order if k not in refs]
    if missing:
        raise KeyError(f"refs.json 缺失引文键: {', '.join(missing)}")
    idx = {k: i + 1 for i, k in enumerate(order)}
    out = KEY.sub(lambda m: f"[{idx[m.group(1)]}]", text)
    if style == "ieee":
        # 将紧邻的 [1][2] 规范化为 IEEE 格式 [1], [2]
        out = re.sub(r"\]\[(?=\d+\])", "], [", out)
    bib = "\n".join(f"[{idx[k]}] {refs[k]}" for k in order)
    return out, bib, idx


def main():
    ap = argparse.ArgumentParser(description="Deterministic first-appearance citation numbering (GB/T 7714 & IEEE).")
    ap.add_argument("file")
    ap.add_argument("--refs", default=None, help="Path to <PROJECT>/.paper/refs.json (auto-discovered if omitted)")
    ap.add_argument("--style", default="gbt7714", choices=["gbt7714", "ieee"])
    ap.add_argument("--out")
    ap.add_argument("--bib")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()

    text = Path(a.file).read_text(encoding="utf-8")
    refs_path = discover_refs(a.file, a.refs)
    refs = load_refs(refs_path)
    if a.check:
        probs = check(text, refs)
        if probs:
            print("; ".join(probs))
            return 1
        print("cite check OK")
        return 0
    if not refs and first_appearance_order(text):
        print("错误：未找到 refs.json，请通过 --refs 指定 <PROJECT>/.paper/refs.json", file=sys.stderr)
        return 2
    try:
        out, bib, idx = number(text, refs, a.style)
    except KeyError as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 1
    if a.out:
        Path(a.out).write_text(out, encoding="utf-8")
    else:
        print(out)
    if a.bib:
        Path(a.bib).write_text((bib + "\n") if bib else "", encoding="utf-8")
    print(json.dumps(idx, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
