import os
OUT = os.path.dirname(os.path.abspath(__file__))

HEAD = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{margin:0;padding:0;background:#fff}
svg{display:block}
</style></head><body>
"""

def arrow_defs(color, sid, size=6):
    return f'''<defs><marker id="{sid}" viewBox="0 0 10 10" refX="9" refY="5"
 markerWidth="{size}" markerHeight="{size}" orient="auto-start-reverse">
 <path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker></defs>'''

# ---------------- simple (good) ----------------
F = "font-family:Arial,Helvetica,sans-serif"
def box(x, y, w, h, text, fill, color="#000", fs=15, sub=None):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#000" stroke-width="1"/>'
    if sub:
        s += f'<text x="{x+w/2}" y="{y+h/2-3}" text-anchor="middle" style="{F};font-size:{fs}px" fill="{color}">{text}</text>'
        s += f'<text x="{x+w/2}" y="{y+h/2+16}" text-anchor="middle" style="{F};font-size:{fs}px" fill="{color}">{sub}</text>'
    else:
        s += f'<text x="{x+w/2}" y="{y+h/2+5}" text-anchor="middle" style="{F};font-size:{fs}px" fill="{color}">{text}</text>'
    return s

def line(x1, y1, x2, y2, color="#000", w=1, mid="a", dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"{d} marker-end="url(#{mid})"/>'

FS = 20
BLUE, PURPLE, ORANGE = "#1b76d2", "#483e8c", "#dc8969"
def tbox(x, y, w, h, lines, fill, color="#fff"):
    r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" ry="7" fill="{fill}" stroke="#222" stroke-width="1.6"/>'
    n = len(lines); lh = FS * 1.2
    y0 = y + h/2 - (n-1)*lh/2 + FS*0.35
    for i, t in enumerate(lines):
        r += f'<text x="{x+w/2}" y="{y0+i*lh}" text-anchor="middle" style="{F};font-size:{FS}px" fill="{color}">{t}</text>'
    return r
def seg(x1, y1, x2, y2, arrow=True, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = ' marker-end="url(#a)"' if arrow else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="1.6" stroke-linecap="square"{d}{m}/>'
W, H = 470, 150
g = ['''<defs><marker id="a" viewBox="0 0 13 9" refX="13" refY="4.5" markerWidth="13" markerHeight="9"
 markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L13,4.5 L0,9 z" fill="#000"/></marker></defs>''']
r1, r2, bh = 2, 104, 44
c1, c2 = r1 + bh/2, r2 + bh/2
mid = (c1 + c2) / 2
g.append(f'<text x="0" y="{mid+7}" style="{F};font-size:{FS}px">image</text>')
fx = 82
g.append(seg(60, mid, fx, mid, arrow=False))
g.append(seg(fx, c1, fx, c2, arrow=False))
vx, sx, mx = 110, 226, 358
g.append(seg(fx, c1, vx - 1, c1)); g.append(seg(fx, c2, vx - 1, c2))
g.append(tbox(vx, r1, 84, bh, ["view 1"], BLUE))
g.append(tbox(vx, r2, 84, bh, ["view 2"], BLUE))
g.append(tbox(sx, r1, 100, bh, ["student"], PURPLE))
g.append(tbox(sx, r2, 100, bh, ["teacher"], PURPLE))
g.append(tbox(mx, r1, 108, r2 + bh - r1, ["match", "outputs"], ORANGE))
for y in (c1, c2):
    g.append(seg(vx + 84, y, sx - 1, y)); g.append(seg(sx + 100, y, mx - 1, y))
g.append(seg(sx + 50, r1 + bh, sx + 50, r2 - 1, dash="5,4"))
g.append(f'<text x="{sx+58}" y="{mid+7}" style="{F};font-size:{FS}px">EMA</text>')
open(f"{OUT}/diagram_simple.html", "w").write(
    HEAD + f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(g) + "</svg></body></html>")

# ---------------- complex (bad): every component in one diagram, small black Times text ----------------
TF = "font-family:'Times New Roman',Times,serif"
fills = {"data": "#dbe8f6", "param": "#e2f0d9", "nonp": "#fff2cc", "loss": "#f8d7d4", "opt": "#e6dcf0"}

def tb(x, y, w, h, title, kind, sub):
    r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fills[kind]}" stroke="#000" stroke-width="1"/>'
    r += f'<text x="{x+w/2}" y="{y+17}" text-anchor="middle" style="{TF};font-size:13px" fill="#000">{title}</text>'
    r += f'<text x="{x+w/2}" y="{y+32}" text-anchor="middle" style="{TF};font-size:10.5px" fill="#000">{sub}</text>'
    return r

def ta(x1, y1, x2, y2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="1"{d} marker-end="url(#t)"/>'

def tp(d, dash=None):
    dd = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="#000" stroke-width="1"{dd} marker-end="url(#t)"/>'

W2, H2 = 990, 420
c = ["<defs><marker id=\"t\" viewBox=\"0 0 10 10\" refX=\"10\" refY=\"5\" markerWidth=\"7\" markerHeight=\"7\" "
     "markerUnits=\"userSpaceOnUse\" orient=\"auto\"><path d=\"M0,0 L10,5 L0,10 z\" fill=\"#000\"/></marker></defs>"]
rows = [
    ("Data Pipeline", 30, "data", [("Raw Images", "ImageNet-1K"), ("Random Crop", "scale (0.08, 1)"), ("Color Jitter", "p = 0.8"),
      ("Gaussian Blur", "σ ∈ [0.1, 2]"), ("Normalize", "μ, σ"), ("Patchify", "16 × 16")]),
    ("Student Branch", 150, "param", [("Patch Embed", "Linear 768"), ("Transformer ×12", "MHSA + FFN"), ("[CLS] Pool", "token 0"),
      ("Projection MLP", "3 layers"), ("Predictor", "2 layers"), ("Softmax (τs)", "τs = 0.1")]),
    ("Teacher Branch", 270, "nonp", [("Patch Embed", "Linear 768"), ("Transformer ×12", "MHSA + FFN"), ("[CLS] Pool", "token 0"),
      ("Projection MLP", "3 layers"), ("Centering", "momentum c"), ("Sharpen (τt)", "τt = 0.04")]),
]
bw, bh, gap, x0 = 104, 40, 22, 112
for label, y, kind, items in rows:
    c.append(f'<rect x="2" y="{y-16}" width="{x0+len(items)*(bw+gap)-gap+12}" height="{bh+32}" fill="none" stroke="#000" stroke-width="0.8" stroke-dasharray="4,3"/>')
    c.append(f'<text x="10" y="{y+bh/2+5}" style="{TF};font-size:13px;font-style:italic" fill="#000">{label}</text>')
    for i, (t, s) in enumerate(items):
        x = x0 + i * (bw + gap)
        c.append(tb(x, y, bw, bh, t, kind, s))
        if i:
            c.append(ta(x - gap + 1, y + bh / 2, x - 1, y + bh / 2))
lx = x0 + 5 * (bw + gap)            # x of the last box in a row
c.append(tp(f"M{lx+bw/2},{30+bh} L{lx+bw/2},106 L{x0+bw/2},106 L{x0+bw/2},149"))
c.append(tp(f"M{lx+bw/2+12},{30+bh} L{lx+bw/2+12},116 L{x0-14},116 L{x0-14},236 L{x0+bw/2},236 L{x0+bw/2},269", dash="3,3"))
ex = x0 + 1 * (bw + gap) + bw / 2
c.append(ta(ex, 150 + bh, ex, 269, dash="5,3"))
c.append(f'<text x="{ex+6}" y="232" style="{TF};font-size:12px;font-style:italic" fill="#000">EMA update (m = 0.996)</text>')
rx = 870
right = [("Cross-Entropy", "loss", "H(Pt, Ps)", 125), ("KoLeo Reg.", "loss", "λ = 0.1", 180),
         ("Total Loss", "loss", "Σ weighted", 235), ("AdamW", "opt", "wd = 0.04", 290), ("Cosine LR", "opt", "warmup 10 ep", 345)]
for t, k, s, y in right:
    c.append(tb(rx, y, 110, 40, t, k, s))
end = lx + bw
c.append(ta(end + 1, 170, rx - 1, 145))
c.append(ta(end + 1, 290, rx - 1, 150))
for y in (165, 220, 275, 330):
    c.append(ta(rx + 55, y, rx + 55, y + 14))
ly = 392
c.append(f'<text x="8" y="{ly+11}" style="{TF};font-size:12px" fill="#000">Legend:</text>')
for i, (k, name) in enumerate([("data", "Data Operation"), ("param", "Trainable"), ("nonp", "Non-Trainable"), ("loss", "Loss"), ("opt", "Optimization")]):
    x = 62 + i * 122
    c.append(f'<rect x="{x}" y="{ly+1}" width="13" height="12" fill="{fills[k]}" stroke="#000" stroke-width="0.8"/>')
    c.append(f'<text x="{x+19}" y="{ly+11}" style="{TF};font-size:12px" fill="#000">{name}</text>')
c.append(f'<text x="4" y="12" style="{TF};font-size:13px" fill="#000">Figure: Overall Training Framework</text>')
open(f"{OUT}/diagram_complex.html", "w").write(
    HEAD + f'<svg width="{W2}" height="{H2}" viewBox="0 0 {W2} {H2}">' + "".join(c) + "</svg></body></html>")
print("done")
