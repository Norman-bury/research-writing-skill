#!/usr/bin/env python3
"""cite_number.py — 引文编号结构性根治。
起草期正文用稳定 key：[@ref01]…[@ref40]（或自定义 key，见 refs.json）。
定稿时按正文首次出现顺序赋 GB/T 7714 顺序编号 [1]…[n]，并生成参考文献表。
--check 只校验（key 是否存在、编号是否已按首次出现递增），不改文件。
用法：
  python3 cite_number.py draft.md --refs refs.json --out numbered.md --bib refs.md
  python3 cite_number.py draft.md --check
"""
import argparse, json, re, sys
from pathlib import Path

KEY = re.compile(r"\[@([A-Za-z0-9_\-]+)\]")
NUM = re.compile(r"\[(\d{1,3})(?:[-–,]\d{1,3})*\]")


def load_refs(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def first_appearance_order(text):
    seen, order = set(), []
    for m in KEY.finditer(text):
        k = m.group(1)
        if k not in seen:
            seen.add(k)
            order.append(k)
    return order


def check(text, refs):
    problems = []
    for k in first_appearance_order(text):
        if k not in refs:
            problems.append(f"未知引文 key: @{k}")
    # 若已含数字编号，校验首次出现顺序递增
    seen, expect = set(), 1
    for m in NUM.finditer(text):
        for n in map(int, re.findall(r"\d+", m.group(0))):
            if n not in seen:
                seen.add(n)
                if n != expect:
                    problems.append(f"编号顺序断裂: 首次出现 [{n}]，期望 [{expect}]")
                expect += 1
    return problems


def number(text, refs):
    order = first_appearance_order(text)
    idx = {k: i + 1 for i, k in enumerate(order)}
    out = KEY.sub(lambda m: f"[{idx[m.group(1)]}]", text)
    bib = "\n".join(f"[{idx[k]}] {refs[k]}" for k in order)
    return out, bib, idx


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--refs", default=str(Path(__file__).resolve().parent.parent / "references" / "refs.json"))
    ap.add_argument("--out")
    ap.add_argument("--bib")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    text = Path(a.file).read_text(encoding="utf-8")
    refs = load_refs(a.refs)
    if a.check:
        probs = check(text, refs)
        if probs:
            print("; ".join(probs))
            return 1
        print("cite check OK")
        return 0
    out, bib, idx = number(text, refs)
    if a.out:
        Path(a.out).write_text(out, encoding="utf-8")
    else:
        print(out)
    if a.bib:
        Path(a.bib).write_text(bib + "\n", encoding="utf-8")
    print(json.dumps(idx, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
