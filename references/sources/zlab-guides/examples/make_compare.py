"""Compose bad-vs-good comparison images with labels drawn on the image.

Usage: python3 make_compare.py   (run inside examples/)
Outputs compare_<name>_en.png and compare_<name>_cn.png.
"""
from PIL import Image, ImageDraw, ImageFont

FONT = "/Library/Fonts/Arial Unicode.ttf"
SCALE = 2            # output scale (source PNGs are resized to width * SCALE)
GAP = 50 * SCALE     # space between the two images
LABEL_H = 34 * SCALE # height reserved for the label row
FS = 18 * SCALE
LABELS = {"en": ("Bad", "Good"), "cn": ("反例", "正例")}
SUFFIX = {  # optional description after Bad / Good
    "pipeline": {"en": ("complex pipeline", "simple idea"), "cn": ("复杂 pipeline", "简单 idea")},
    "ai_style": {"en": ("AI style", "authentic style"), "cn": ("AI 风格", "自然风格")},
}
RED, GREEN = (192, 57, 43), (46, 125, 50)

PAIRS = {  # name: (bad file, bad width, good file, good width), widths in 1x px
    "pipeline": ("diagram_complex.png", 640, "diagram_simple.png", 280),
    "ai_style": ("diagram_ai_style.png", 400, "diagram_simple.png", 330),
    "table": ("bad_table.png", 420, "good_table.png", 360),
    "page": ("page_bad.png", 340, "page_good.png", 340),
}

def load(path, w):
    im = Image.open(path).convert("RGB")
    w *= SCALE
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)

font = ImageFont.truetype(FONT, FS)
for name, (bf, bw, gf, gw) in PAIRS.items():
    b, g = load(bf, bw), load(gf, gw)
    H = LABEL_H + max(b.height, g.height)
    for lang, (bt, gt) in LABELS.items():
        if name in SUFFIX:
            sep = ": " if lang == "en" else "："
            bs, gs = SUFFIX[name][lang]
            bt, gt = bt + sep + bs, gt + sep + gs
        out = Image.new("RGB", (b.width + GAP + g.width, H), "white")
        d = ImageDraw.Draw(out)
        for im, x, mark, color, text in [(b, 0, "✗", RED, bt), (g, b.width + GAP, "✓", GREEN, gt)]:
            out.paste(im, (x, LABEL_H + (H - LABEL_H - im.height) // 2))
            mw = d.textlength(mark + " ", font=font)
            tw = mw + d.textlength(text, font=font)
            x0 = x + (im.width - tw) / 2
            d.text((x0, 0), mark + " ", font=font, fill=color)
            d.text((x0 + mw, 0), text, font=font, fill=(0, 0, 0))
        # dashed vertical separator in the middle of the gap
        sx = b.width + GAP // 2
        dash, space = 6 * SCALE, 5 * SCALE
        for y in range(0, H, dash + space):
            d.line([(sx, y), (sx, min(y + dash, H))], fill=(0, 0, 0), width=SCALE)
        out.save(f"compare_{name}_{lang}.png")
        print(f"compare_{name}_{lang}.png", out.size)
