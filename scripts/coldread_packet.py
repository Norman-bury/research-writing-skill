#!/usr/bin/env python3
"""coldread_packet.py — 构建冷读包（Visual Goldfish）：只含渲染图 + 独立图题/表题。
排除 story-brief、既往结论、聊天史、正文论证；审者只看包内材料给 PASS/FAIL/N/A/UNINSPECTED。
用法：python3 coldread_packet.py chapter.md --out .paper/coldread [--figdir DIR]
"""
import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path

CAP_ZH = re.compile(r"^(?:图|表)\s*\d+(?:[\.\-]\d+)*\s*(?:[:：]|\s+)\S.{0,75}$")
CAP_ZH_BODY = re.compile(r"^(?:图|表)\s*\d+(?:[\.\-]\d+)*\s*(?:展示|给出|列出|对比|显示|统计|汇总|呈现|表明|反映|说明|中|的|所示)")
CAP_EN = re.compile(r"^(?:Figure|Table|Fig\.)\s*\d+(?:[\.\-]\d+)*\s*(?:[:\.]|\s+)\S.{0,120}$")
CAP_EN_BODY = re.compile(
    r"^(?:Figure|Table|Fig\.)\s*\d+(?:[\.\-]\d+)*\s+(?:shows?|presents?|lists?|compares?|illustrates?|summarizes?|reports?)\b",
    re.I,
)
IMG = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")


def is_caption(line):
    s = line.strip()
    if CAP_ZH_BODY.match(s) or CAP_EN_BODY.match(s):
        return False
    if CAP_ZH.match(s) and not re.search(r"[。！？].+", s):
        return True
    if CAP_EN.match(s) and not re.search(r"[.!?]\s+[A-Z]", s):
        return True
    return False


def main():
    ap = argparse.ArgumentParser(description="Build an isolated figure/caption cold-read packet.")
    ap.add_argument("file")
    ap.add_argument("--out", required=True)
    ap.add_argument("--figdir")
    a = ap.parse_args()
    src = Path(a.file)
    text = src.read_text(encoding="utf-8")
    out = Path(a.out)
    (out / "figures").mkdir(parents=True, exist_ok=True)
    caps, figs = [], []
    for line in text.splitlines():
        if is_caption(line):
            caps.append(line.strip())
    for m in IMG.finditer(text):
        p = (src.parent / m.group(1)).resolve()
        if a.figdir:
            alt = Path(a.figdir) / p.name
            if alt.exists():
                p = alt
        if p.exists():
            dst = out / "figures" / p.name
            shutil.copyfile(p, dst)
            figs.append({"file": f"figures/{p.name}", "sha256": hashlib.sha256(dst.read_bytes()).hexdigest()})
    (out / "captions.md").write_text("\n\n".join(caps) + ("\n" if caps else ""), encoding="utf-8")
    manifest = {
        "source": str(src),
        "figures": figs,
        "caption_count": len(caps),
        "excludes": ["story-brief", "prior verdicts", "chat history", "body argument"],
        "verdict_scale": ["PASS", "FAIL", "N/A", "UNINSPECTED"],
        "note": "agent cold-read != human signoff",
    }
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"figures": len(figs), "captions": len(caps)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
