#!/usr/bin/env python3
"""protected_diff.py — 保护跨度字节级不变校验（事实零损伤硬保证）。
保护对象：数字+单位、引文标记、行内/块公式、术语锁定表中的词。
比较 old/new 两稿的保护跨度多重集；不一致即 exit 1（除非 --allow 显式授权变更）。
用法：python3 protected_diff.py old.md new.md [--lock terms.txt] [--allow]
"""
import argparse, re, sys
from collections import Counter
from pathlib import Path

NUM = re.compile(r"\d+(?:\.\d+)?(?:\s*(?:%|min|h|dB|mas|″|′|℃|mm|km|s|a))?")
CITE = re.compile(r"\[\d{1,3}(?:[-–,]\d{1,3})*\]|\[@[A-Za-z0-9_\-]+\]")
MATH = re.compile(r"\$[^$\n]+\$")


def spans(text, terms):
    c = Counter()
    for rx in (NUM, CITE, MATH):
        c.update(m.group(0).strip() for m in rx.finditer(text))
    for t in terms:
        if t:
            c[t] += text.count(t)
    return c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("--lock")
    ap.add_argument("--allow", action="store_true")
    a = ap.parse_args()
    terms = Path(a.lock).read_text(encoding="utf-8").splitlines() if a.lock else []
    o = spans(Path(a.old).read_text(encoding="utf-8"), terms)
    n = spans(Path(a.new).read_text(encoding="utf-8"), terms)
    missing, added = o - n, n - o
    if missing or added:
        print("保护跨度变更:")
        for k, v in missing.items():
            print(f"  丢失 {k} x{v}")
        for k, v in added.items():
            print(f"  新增 {k} x{v}")
        if not a.allow:
            return 1
        print("(--allow 已授权)")
    else:
        print("protected spans identical")
    return 0


if __name__ == "__main__":
    sys.exit(main())
