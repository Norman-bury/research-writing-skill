"""Font-size / caption demo (all wrong vs. all right), typeset with the official CVPR template.

Usage: python3 make_page_demo.py   (run inside examples/)
Needs pdflatex and pdftoppm. page_demo/cvpr.sty is from https://github.com/cvpr-org/author-kit.
Outputs page_bad.png / page_good.png: a one-column CVPR figure with its caption.
The plots follow the lab plot template (Fig. 8): Arial, thick lines, large markers, dashed grid.
"""
import os
import subprocess
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageChops

D = "page_demo"
FIG_W, FIG_H = 3.25, 2.1          # inches; CVPR column width is about 3.25 in

xs = [1, 2, 4, 8, 16, 32]
ours = [62.0, 68.5, 73.8, 77.6, 80.1, 81.4]
base = [55.2, 60.1, 65.0, 69.3, 73.0, 75.8]

def plot(path, fs):
    """fs: (ticks, labels, legend, title) font sizes in pt."""
    tick, label, leg, title = fs
    plt.rcParams.update({"font.family": "Arial", "pdf.fonttype": 42})
    fig, ax = plt.subplots(figsize=(FIG_W, FIG_H))
    pos = range(len(xs))                      # evenly spaced categories, as in the template
    ax.plot(pos, ours, "-^", color="#1b76d2", lw=2.2, ms=6, label="Ours")
    ax.plot(pos, base, "-v", color="#dc8969", lw=2.2, ms=6, label="Baseline")
    ax.set_xticks(list(pos), [str(v) for v in xs])
    ax.set_yticks([55, 60, 65, 70, 75, 80])
    ax.tick_params(labelsize=tick)
    ax.set_xlabel("Training Compute (GPU days)", fontsize=label)
    ax.set_ylabel("Top-1 Accuracy (%)", fontsize=label)
    ax.set_title("ImageNet-1K", fontsize=title)
    ax.grid(True, ls="--", lw=0.6, color="#b0b0b0")
    ax.legend(loc="lower right", fontsize=leg, fancybox=True, framealpha=1, edgecolor="#d0d0d0")
    fig.tight_layout(pad=0.1)
    fig.savefig(path, bbox_inches="tight", pad_inches=0.01)
    plt.close(fig)

CAPTION = r"Accuracy vs. training compute on ImageNet-1K."
PAGES = {
    "bad": dict(fs=(4.5, 5, 4.5, 5.5)),   # plot text much smaller than the caption
    "good": dict(fs=(8, 9, 8, 9.5)),      # plot text close to the caption size
}

TEX = r"""\documentclass[10pt,twocolumn,letterpaper]{article}
\usepackage{cvpr}
\pagestyle{empty}
\begin{document}
\setcounter{figure}{2}
\begin{figure}[h!]
\centering
\includegraphics[width=\linewidth]{page_%(name)s_plot.pdf}
\caption{%(caption)s}
\end{figure}
\end{document}
"""

for name, p in PAGES.items():
    plot(f"{D}/page_{name}_plot.pdf", p["fs"])
    open(f"{D}/page_{name}.tex", "w").write(TEX % dict(name=name, caption=CAPTION))
    subprocess.run(["pdflatex", "-interaction=nonstopmode", f"page_{name}.tex"], cwd=D, stdout=subprocess.DEVNULL)
    subprocess.run(["pdftoppm", "-r", "300", "-png", "-singlefile", f"page_{name}.pdf", f"../page_{name}"], cwd=D)
    im = Image.open(f"page_{name}.png").convert("RGB")
    x0, y0, x1, y1 = ImageChops.difference(im, Image.new("RGB", im.size, "white")).getbbox()
    im.crop((x0 - 12, y0 - 12, x1 + 12, y1 + 12)).save(f"page_{name}.png")
    for ext in ("aux", "log", "pdf"):
        if os.path.exists(f"{D}/page_{name}.{ext}"):
            os.remove(f"{D}/page_{name}.{ext}")

# pad both to the same height (top aligned) so the two columns line up
ims = {n: Image.open(f"page_{n}.png").convert("RGB") for n in PAGES}
h = max(im.height for im in ims.values())
for n, im in ims.items():
    out = Image.new("RGB", (im.width, h), "white"); out.paste(im, (0, 0)); out.save(f"page_{n}.png")
    print(f"page_{n}.png", out.size)
