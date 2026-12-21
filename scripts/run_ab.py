#!/usr/bin/env python3
"""run_ab.py — 写作与去 AI 味改动 A/B 盲评准备 + 机械指标与保护跨度对比。
cases 目录每个 case.md 含 `## OLD` 与 `## NEW` 两块（可选顶部 `<!-- lang: zh|en; style: ... -->`）。
输出：
  mechanical.json（两条件 thesis_scan 命中对比 + protected_diff 保护跨度零损伤核验）
  blind/（打乱标签 A/B 的文本 + judge_rubric.md，供独立审者盲评；不含条件标签）
用法：python3 run_ab.py cases_dir --out outdir [--seed 7]
"""
import argparse
import json
import random
import re
import subprocess
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
RUBRIC = """# 盲评 rubric（独立审者，不知条件标签）
对每份文本按 1–5 打分五个维度：
1. coherence（论证连贯）：节间/句间因果咬合；
2. proportion（证据成比例）：论断不超证据、无空洞拔高；
3. specificity（具体性）：用机制/数字/边界替代空泛形容词；
4. register（学术语体）：正式克制、无 AI 腔也无假口语过矫正；
5. fidelity（信息保全）：公式、数字、单位、引文、限定条件完整无损。
输出 JSON：{id: {coherence, proportion, specificity, register, fidelity, note}}。
不要猜测哪份是“旧版”或“新版”，只按文本质量客观打分。
"""


def parse_meta(text):
    lang = "zh"
    cstyle = None
    m = re.search(r"<!--\s*([^>]+?)\s*-->", text)
    if m:
        body = m.group(1)
        ml = re.search(r"lang\s*:\s*(zh|en)", body, re.I)
        if ml:
            lang = ml.group(1).lower()
        ms = re.search(r"style\s*:\s*([a-z0-9_]+)", body, re.I)
        if ms:
            cstyle = ms.group(1).lower()
    else:
        cjk = len(re.findall(r"[一-鿿]", text))
        if cjk < 20:
            lang = "en"
    if not cstyle:
        cstyle = "gbt7714_numeric" if lang == "zh" else "ieee_numeric"
    return lang, cstyle


def split_blocks(text):
    old = re.search(r"## OLD\n(.*?)(?=\n## NEW|\Z)", text, re.S)
    new = re.search(r"## NEW\n(.*)", text, re.S)
    return (old.group(1).strip() if old else ""), (new.group(1).strip() if new else "")


def metrics(text, tmp, lang, cstyle):
    tmp.write_text(text + "\n", encoding="utf-8")
    r = subprocess.run(
        [
            sys.executable,
            str(SKILL / "scripts" / "thesis_scan.py"),
            str(tmp),
            "--lang", lang,
            "--citation-style", cstyle,
            "--profile", "light",
        ],
        capture_output=True,
        text=True,
    )
    counts = {}
    for m in re.finditer(r"\[(.+?)·(硬闸|提示)\]", r.stdout):
        counts[m.group(1)] = counts.get(m.group(1), 0) + 1
    return {
        "lang": lang,
        "citation_style": cstyle,
        "hard_fail": r.returncode != 0,
        "total_hits": sum(counts.values()),
        "hits": counts,
        "chars": len(re.sub(r"\s", "", text)),
    }


def check_protected(old_text, new_text, tmp_old, tmp_new):
    tmp_old.write_text(old_text + "\n", encoding="utf-8")
    tmp_new.write_text(new_text + "\n", encoding="utf-8")
    r = subprocess.run(
        [sys.executable, str(SKILL / "scripts" / "protected_diff.py"), str(tmp_old), str(tmp_new)],
        capture_output=True,
        text=True,
    )
    return {"ok": r.returncode == 0, "detail": r.stdout.strip()}


def main():
    ap = argparse.ArgumentParser(description="Prepare blind A/B evaluation packets and mechanical metrics.")
    ap.add_argument("cases")
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    out = Path(a.out)
    (out / "blind").mkdir(parents=True, exist_ok=True)
    rng = random.Random(a.seed)
    mech, items = {}, []
    tmp = out / "_tmp.md"
    tmp_old = out / "_tmp_old.md"
    tmp_new = out / "_tmp_new.md"

    for case in sorted(Path(a.cases).glob("*.md")):
        raw = case.read_text(encoding="utf-8")
        lang, cstyle = parse_meta(raw)
        old, new = split_blocks(raw)
        mech[case.stem] = {
            "OLD": metrics(old, tmp, lang, cstyle),
            "NEW": metrics(new, tmp, lang, cstyle),
            "protected_diff": check_protected(old, new, tmp_old, tmp_new),
        }
        labels = ["A", "B"]
        rng.shuffle(labels)
        mapping = {labels[0]: "OLD", labels[1]: "NEW"}
        for lab, cond in mapping.items():
            body = old if cond == "OLD" else new
            (out / "blind" / f"{case.stem}_{lab}.md").write_text(body + "\n", encoding="utf-8")
        items.append({"case": case.stem, "lang": lang, "blind_map": mapping})

    (out / "mechanical.json").write_text(json.dumps(mech, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "blind" / "judge_rubric.md").write_text(RUBRIC, encoding="utf-8")
    (out / "blind_map.secret.json").write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for p in (tmp, tmp_old, tmp_new):
        p.unlink(missing_ok=True)
    print(json.dumps(mech, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
