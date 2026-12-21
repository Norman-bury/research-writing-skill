#!/usr/bin/env python3
"""coldread_packet.py — 构建冷读包（EGM Visual Goldfish）：只含渲染图 + caption。
排除 story-brief、既往结论、聊天史、正文论证；审者只看包内材料给 PASS/FAIL/N/A/UNINSPECTED。
用法：python3 coldread_packet.py chapter.md --out .workflow/coldread [--figdir DIR]
"""
import argparse, hashlib, json, re, shutil
from pathlib import Path

CAP = re.compile(r"^(图|表|Figure|Table)\s*\d+[\.\d]*\s+.*$")
IMG = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")


def main():
    ap = argparse.ArgumentParser()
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
        if CAP.match(line.strip()):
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
    (out / "captions.md").write_text("\n\n".join(caps) + "\n", encoding="utf-8")
    manifest = {"source": str(src), "figures": figs, "caption_count": len(caps),
                "excludes": ["story-brief", "prior verdicts", "chat history", "body argument"],
                "verdict_scale": ["PASS", "FAIL", "N/A", "UNINSPECTED"],
                "note": "agent cold-read != human signoff"}
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"figures": len(figs), "captions": len(caps)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
