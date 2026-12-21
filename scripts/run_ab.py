#!/usr/bin/env python3
"""run_ab.py — skill 改动 A/B 盲评准备 + 机械指标对比。
cases 目录每个 case.md 含 `## OLD` 与 `## NEW` 两块。输出：
  mechanical.json（两条件 thesis_scan 计数对比）
  blind/（打乱标签 A/B 的文本 + judge_rubric.md，供独立审者盲评；不含条件标签）
用法：python3 run_ab.py cases_dir --out outdir [--seed 7]
"""
import argparse, json, random, re, subprocess, sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
RUBRIC = """# 盲评 rubric（独立审者，不知条件标签）
对每份文本按 1–5 打分五个维度：论证连贯（节间/句间因果咬合）、证据成比例（论断不超证据）、
具体性（机制/数字而非形容词）、学术语体（正式克制、无AI腔/假口语）、信息保全（事实/限定不丢失）。
输出 JSON：{id: {coherence, proportion, specificity, register, fidelity, note}}。
不要猜测哪份是"新规则"产物；只按文本质量判。"""


def split_blocks(text):
    old = re.search(r"## OLD\n(.*?)(?=\n## NEW|\Z)", text, re.S)
    new = re.search(r"## NEW\n(.*)", text, re.S)
    return (old.group(1).strip() if old else ""), (new.group(1).strip() if new else "")


def metrics(text, tmp):
    tmp.write_text(text, encoding="utf-8")
    r = subprocess.run([sys.executable, str(SKILL / "scripts" / "thesis_scan.py"), str(tmp), "--fail-on", "half,citeorder"],
                       capture_output=True, text=True)
    counts = {}
    for m in re.finditer(r"\[(.+?)·(硬闸|提示)\]", r.stdout):
        counts[m.group(1)] = counts.get(m.group(1), 0) + 1
    return {"hard_fail": r.returncode == 1, "hits": counts, "chars": len(re.sub(r"\s", "", text))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cases")
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    out = Path(a.out)
    (out / "blind").mkdir(parents=True, exist_ok=True)
    rng = random.Random(a.seed)
    mech, items = {}, []
    tmp = out / "_tmp.md"
    for case in sorted(Path(a.cases).glob("*.md")):
        old, new = split_blocks(case.read_text(encoding="utf-8"))
        mech[case.stem] = {"OLD": metrics(old, tmp), "NEW": metrics(new, tmp)}
        labels = ["A", "B"]
        rng.shuffle(labels)
        mapping = {labels[0]: "OLD", labels[1]: "NEW"}
        for lab, cond in mapping.items():
            body = old if cond == "OLD" else new
            (out / "blind" / f"{case.stem}_{lab}.md").write_text(body + "\n", encoding="utf-8")
        items.append({"case": case.stem, "blind_map": mapping})
    (out / "mechanical.json").write_text(json.dumps(mech, ensure_ascii=False, indent=2), encoding="utf-8")
    (out / "blind" / "judge_rubric.md").write_text(RUBRIC, encoding="utf-8")
    (out / "blind_map.secret.json").write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.unlink(missing_ok=True)
    print(json.dumps(mech, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
