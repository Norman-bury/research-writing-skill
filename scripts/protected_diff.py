#!/usr/bin/env python3
"""protected_diff.py — 保护跨度字节级不变校验（事实零损伤硬保证）。
保护对象：数字+单位（含 \\%）、引文标记（[@key]/[n]/LaTeX \\cite*/括号作者-年份）、
LaTeX \\ref/\\eqref/\\label、行内与块级数学公式、统计记号（p<0.05 等）、以及项目锁定术语表。
比较 old/new 两稿的保护跨度多重集；不一致即 exit 1（除非 --allow 显式授权变更）。
用法：python3 protected_diff.py old.md new.md [--lock .paper/lock-terms.txt] [--allow]
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

NUM = re.compile(
    r"\d+(?:\.\d+)?(?:\s*(?:\\%|%|″|′|℃|(?:min|ms|Hz|kHz|MHz|dB|mas|mm|cm|km|kg|mg|mL|GB|MB|TB|h|d|s|K|m|g|L|a)(?![A-Za-z_])))?"
)
CITE = re.compile(r"\[\d{1,3}(?:\s*[-–,]\s*\d{1,3})*\]|\[@[A-Za-z0-9_\-]+\]")
LATEX_CMD = re.compile(r"\\(?:cite[a-z]*\*?(?:\[[^\]]*\])?|ref|eqref|autoref|label)\{[^}]+\}")
AUTHOR_YEAR = re.compile(
    r"(?:\([A-Z][A-Za-z\-]+(?:\s+(?:et\s+al\.|&\s+[A-Z][A-Za-z\-]+|and\s+[A-Z][A-Za-z\-]+))?,\s*(?:19|20)\d{2}[a-z]?(?:;\s*[A-Z][A-Za-z\-]+[^)]*(?:19|20)\d{2}[a-z]?)*\)"
    r"|（[一-鿿A-Za-z·]+(?:等)?[，,]\s*(?:19|20)\d{2}[a-z]?）)"
)
MATH_BLOCK = re.compile(r"\$\$[\s\S]+?\$\$")
MATH_INLINE = re.compile(r"(?<!\$)\$(?!\$)[^$\n]+\$(?!\$)")
STAT = re.compile(r"\b(?:p\s*[<>=≤≥]\s*0?\.\d+|R\^2\s*=\s*0?\.\d+|F1\s*=\s*\d+(?:\.\d+)?|95%\s*CI)\b", re.I)


def load_lock_terms(path):
    if not path:
        return []
    terms = []
    for raw in Path(path).read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        terms.append(s)
    return terms


def spans(text, terms):
    c = Counter()
    for rx in (MATH_BLOCK, MATH_INLINE, LATEX_CMD, CITE, AUTHOR_YEAR, STAT, NUM):
        c.update(re.sub(r"\s+", " ", m.group(0).strip()) for m in rx.finditer(text))
    for t in terms:
        if t:
            c[f"TERM:{t}"] += text.count(t)
    return c


def diff_texts(old_text, new_text, terms=None):
    terms = terms or []
    o = spans(old_text, terms)
    n = spans(new_text, terms)
    return o - n, n - o


def main():
    ap = argparse.ArgumentParser(description="Verify byte-level preservation of protected academic spans.")
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("--lock", help="Optional lock-terms.txt path (ignores # comments and blank lines)")
    ap.add_argument("--allow", action="store_true")
    a = ap.parse_args()
    terms = load_lock_terms(a.lock)
    missing, added = diff_texts(
        Path(a.old).read_text(encoding="utf-8"),
        Path(a.new).read_text(encoding="utf-8"),
        terms,
    )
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
