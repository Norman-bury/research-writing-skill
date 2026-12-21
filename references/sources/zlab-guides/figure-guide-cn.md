> Source: https://github.com/zlab-princeton-internal/figure-guide (`README_CN.md`)
> Author: Zhuang Liu / Zhuang Liu Lab @ Princeton University
> License: CC-BY-4.0

# 图表制作指南

Zhuang Liu Lab @ Princeton University · By [Zhuang Liu](https://liuzhuang13.github.io/)

[English Version](figure-guide-en.md)

**相关**: [Writing Guide](writing-guide-cn.md)

> 本指南最初是写给我们组内成员的。欢迎其他人参考或改编使用。

## 总则

- **一个好的 paper，读者扫一眼几个核心 figure 和 table 就能明白你最重要的 claim 和结论。** 最多再看一下 caption，最好连 caption 都不用看。如果读者必须读正文才能理解你最重要的图表，说明图表做得不够 clear、context 给得不够。

## 字体（最常见的问题）

- **图中所有文字请使用 Arial（或 Helvetica）**（包括示意图、流程图、plot、坐标轴标签等）。避免在图中使用衬线字体（如 Times New Roman），除非你有意选用其他简洁的字体。Fig. 3 左边用的是衬线字体（Times New Roman），右边是无衬线字体（Arial）。
- **检查图中的图例、标题、刻度、坐标轴标签以及其他所有文字。** 大小应与 caption 接近。可以稍大，但不应比 caption 小很多。最常见的问题是字太小，看着非常难受。建议在编译后的 PDF 中以 100% 缩放检查（Fig. 1）。

> **Fig. 1** — 左边：图里的字比 caption 小很多。右边：图里的字和 caption 差不多大。源文件：[代码](examples/make_page_demo.py)。
>
> <img src="examples/compare_page_cn.png" width="730">

## 内容

- 多放具体的 examples（数据集样本、环境截图、模型输出等），让读者能直观看到你的数据和结果长什么样。尤其是数据相关的工作。

- 如果你的工作涉及 vision generation，论文中一定要展示 generation samples，不能只有数值表格和 plot。
- 考虑加一段伪代码来描述核心算法。这对 clarity 很有帮助。方法简单时甚至可以直接用真实代码（如 PyTorch）；伪代码几乎总能让方法更清楚（Fig. 2）。

> **Fig. 2** — 直接用 PyTorch 代码描述算法，几行就说清楚了。From [Wanda](https://arxiv.org/abs/2306.11695).
>
> <img src="examples/wanda_algo.png" width="350">


## 示意图

- **核心 idea 用一张简单的图表达出来。** 如果你的方法本身是多步 pipeline，主图也可以只画关键步骤；完整的 pipeline 和所有 component 放到后面的图或附录里。避免把所有细节塞进一张图（上下三四行、左右几列、每个 component 都有标注和颜色）（Fig. 3、Fig. 4）。

> **Fig. 3** — 同一个 idea 的两种画法。左边是把所有 component 都塞进一张图，文字用的是小号黑色衬线字体 Times New Roman（每一步都画成框、带图例、箭头跨行乱走）；右边是一张简单的图，用无衬线字体 Arial，只画核心 idea。源文件：[复杂版](examples/diagram_complex.html)、[简单版](examples/diagram_simple.html)。
>
> <img src="examples/compare_pipeline_cn.png" width="970">

> **Fig. 4** — 用一张简洁的图表达整个核心机制。From [MoCo](https://arxiv.org/abs/1911.05722).
>
> <img src="examples/moco_fig1.png" width="300">

- 可以用对比的方式（旧方法 vs 你的方法），让 idea 一目了然（Fig. 5）。

> **Fig. 5** — 左右对比，用具体数字演示两种方法的差异，一看就懂。From [Wanda](https://arxiv.org/abs/2306.11695).
>
> <img src="examples/wanda_fig1.png" width="700">

- 文字、边框和箭头默认用纯黑色。灰色可以用于次要元素，但不能是图里最深的颜色，否则看起来像网页，不像学术论文。
- 示意图/流程图中的文字一般不要加粗。加粗不会让文字更清晰。最多只对极少数需要强调的词加粗，不要整类文字都加粗。
- 图内部不要太松散也不要太拥挤。箭头不要太长，box 和 box 之间不要隔太远。箭头应该基本填满两个 box 之间的空隙，不要出现"两个 box 隔很大一段空白、中间只有一小截箭头"的情况。
- 方框中的文字大小要和框的大小匹配。文字不能在框内四面都离边很远，至少上下或左右要贴近框边。
- 方框/矩形加黑色细边框，看起来更精致。
- 示意图中的箭头用纯黑、细、无边框、锐利的样式（PPT 中的默认细箭头即可）。
- 尽量去掉无意义的分隔线和边框，可以用背景色块代替（Fig. 7）。
- 配色可以考虑深色底 + 白色文字的风格（Fig. 6）。

> **Fig. 6** — 细箭头 + 黑色细边框 + 深色底白字 + 文字贴合框大小。From [DyT](https://arxiv.org/abs/2503.10622).
>
> <img src="examples/dyt_diagram.png" width="500">

> **Fig. 7** — 统一用一种浅色背景，用白色间隙代替分隔线；每一格也都给了具体样例。From [Vero](https://arxiv.org/abs/2604.04917).
>
> <img src="examples/reward_types.png" width="700">

- 大的 box（比如带颜色的 prompt 框）应该四面封闭，即使跨页也是。每一截都要看起来完整。


## Plot（matplotlib）

- Plot 可以考虑使用 matplotlib。
- 配色要反复调整，避免随意选。推荐配色：#483e8c、#1b76d2、#dc8969。也可以参考 DyT 和 MoCo 论文的配色方案，以及 Fig. 7 中的浅色背景。
- 折线图、scatter plot 等一般应该是宽略大于高的矩形，不要用正方形，更不要高大于宽。微微偏胖一点比较好看。
- 柱状图的 bar 推荐用纯粹的矩形，不要用圆角。
- 折线图考虑加很淡的虚线网格作为背景，增加结构感，方便读者读取数值。
- Y 轴刻度应该是整齐的数值。不要让 matplotlib 自动生成刻度值（如 30.3, 71.1, 96.9），这样的值很难读。手动设置为整齐的数值（如 30, 50, 70，或 7.5, 8.0, 8.5）。
- Heatmap 的配色不容易调好。避免红绿配色，色弱读者很难分辨；可以考虑蓝橙配色。
- 可以考虑使用这个[模板](https://colab.research.google.com/drive/1qNRjVUKKWr_9oKR1StkBW4ojTWewuq2W?usp=sharing)制作图表。注意它使用刻度、字号、网格、图例等的方式。你可以按自己的需要和喜好修改（Fig. 8）。

> **Fig. 8** — 用模板做出来的图：横向矩形、刻度是整齐的数值、淡淡的虚线网格、文字大而清晰。From [Wanda](https://arxiv.org/abs/2306.11695).
>
> <img src="examples/plot_template.png" width="350">


## 表格

- **表格去掉所有竖线。** 大多数情况下表格不带竖线更好看。参考 Kaiming He 的论文，他的表格从不使用竖线（Fig. 9）。
- 行与行之间要留够空间，不要挤在一起。
- 数字列设成一样的宽度，每列表头在数字正上方居中。
- 只加粗每列最好的结果，不要整行或表头都加粗。

> **Fig. 9** — 全错 vs. 全对。左边的表格违反了上面这些规则（以及 caption 和数字的规则），右边的表格都做到了。源文件：[反例](examples/bad_table.tex)、[正例](examples/good_table.tex)。
>
> <img src="examples/compare_table_cn.png" width="830">

<details>
<summary>正例表格的 LaTeX 代码</summary>

```latex
% 用到下面的 x 列类型、\tablestyle 和 \shline
\begin{table}[t]
{\tablestyle{4pt}{1.1}
\begin{tabular}{lx{54}x{54}x{54}}
method & top-1 acc. (\%) & params (M) & FLOPs (G) \\
\shline
ResNet-50 & 76.1 & 25.6 & 4.1 \\
ViT-B & 81.8 & 86.6 & 17.6 \\
ours & \textbf{83.1} & 28.4 & 4.5 \\
\shline
\end{tabular}}
\caption{Comparison with previous methods on ImageNet.}
\end{table}
```

</details>

- 想让表格间距更整齐，可以考虑 [MAE](https://arxiv.org/abs/2111.06377) 里的这些命令。`x` 列类型给出固定宽度、居中的列，例如 `x{40}`；`\tablestyle{4pt}{1.05}` 设置列间距和行距（同时居中、用小号字体）；`\shline` 画一条更粗的横线，例如放在表头下面。

```latex
% 固定宽度、居中的列，例如 x{40}
\usepackage{array}
\newcolumntype{x}[1]{>{\centering\arraybackslash}p{#1pt}}

% 更粗的横线，例如放在表头下面
\newlength\savewidth
\newcommand\shline{\noalign{\global\savewidth\arrayrulewidth
  \global\arrayrulewidth 1pt}\hline\noalign{\global\arrayrulewidth\savewidth}}

% 列间距和行距，例如 \tablestyle{4pt}{1.05}
\newcommand{\tablestyle}[2]{\setlength{\tabcolsep}{#1}%
  \renewcommand{\arraystretch}{#2}\centering\footnotesize}
```

## Caption

- **重要的 figure 和 table，caption 一定要足够详细。** 核心结果的 caption 不能只有一行甚至半行。
- Caption 要比正文小一两号，例如 `\captionsetup{font=footnotesize}`（或至少 `font=small`），前提是不违反会议的格式规定。扫一眼页面就应该能区分 caption 和正文；如果两者一样大，页面会显得杂乱。
- 图和表的 caption 都放在下方，一般这样更好看。如果会议另有要求，按会议要求。
- 注意图与 caption、caption 与正文之间的间距。这个间距经常要么太大要么太小，需要手动调整。只要你 aware 这件事，就会调到合适的距离。


## 布局

- 核心 message 的图应该占整行（full width）。不要为了省空间和不相关的图挤在一起。一行图应该只传达一个概念。如果只有一张重要的图，宁可旁边再做一张相关的图凑满一行，也不要把它和无关的 ablation 拼在一起。
- **图表和引用它的文字距离不要超过半页。** 早期的 figure（如 Figure 1/2）可以为了 framing 往前提，但从实验部分开始要严格靠近引用位置。
- 所有图表在正文中至少引用一次。
- 不重要的图（ablation、side analysis）可以一行放两个。
- 如果实在凑不满一行，用 wrapfigure 嵌在文字旁边，不要硬凑。
- 并排的两张图，中间的间隙要相对于页面居中（或接近居中）。不要因为左图有 y 轴 label/ticks 就把整体往右挤，宁可右边留白或把图缩小一点，保持视觉对称。如果有总标题（caption），也要相对页面居中。
- 并排子图要注意垂直对齐：左右两图包括标题、标注在内的整体视觉重心要平齐。设计时尽量让左右两图的结构一致（都有上方标题，或都没有），避免一边有标题一边没有导致难以对齐。如果 caption 是分开的（如 (a) 和 (b)），caption 的第一行要对齐，行数也尽量接近。


## 多样性与节奏

- 图表类型要有 variety：折线图、柱状图、heatmap、示意图等混合使用，不要全是同一种。表格大小也应有些变化。即使是彩色的表格连续看也会疲劳，要混合图片、qualitative samples、示意图等。但不要为了变化而强行变化，自然为主。
- 图和表在论文中要穿插分布，不要某一页全是图、另一页全是表，也不要开头一个大图，后面全是表格和折线图。整体要有节奏感和美感。
- 尽量避免连续两页没有任何图表。一页没有图表的情况也要尽量少。
- 可参考 [Cambrian-1](https://arxiv.org/abs/2406.16860) 等论文的图表编排。

## 工具与导出

- **plot 和示意图都导出为 PDF**（矢量图），尽量不用 PNG/JPG。放大不模糊，文字可选中。照片和生成样例本身就是像素图，用 JPG 或 PNG 即可。
- 裁掉图四周的白边，让图用满可用宽度。matplotlib 用 `bbox_inches='tight'`；其他 PDF 用 `pdfcrop`（TeX Live 自带）。
- 示意图可以考虑用 coding agent（例如 Claude Code、Codex）配合 HTML/CSS 或 Python 来做。代码比 PowerPoint/Keynote 更容易迭代和分享；源文件和 PDF 放在一起。需要大量手动排版的图仍可用 PowerPoint/Keynote。建议不用 Google Slides。
- 用 HTML 做图时，PDF 必须是矢量的：用 Chrome 的打印成 PDF。HTML 先转 PNG 再转 PDF，放大会模糊。
- 避免 AI 生成 HTML 的典型风格：粗体、全大写短语、灰色线条、灰色文字（Fig. 10）。

> **Fig. 10** — 同一张图的两种风格。左边是典型的 AI 生成 HTML 风格（全大写标签、粗体和灰色文字、阴影、灰色弯箭头、灰色分隔线）；右边是简洁的学术论文风格。源文件：[AI 风格](examples/diagram_ai_style.html)、[学术风格](examples/diagram_simple.html)。
>
> <img src="examples/compare_ai_style_cn.png" width="780">

- 让 agent 在一个 HTML 页面里并排给出 3–4 个布局方案，从中挑一个，而不是在一个方案上一点点改。
- 不要过度依赖文生图的 AI 模型直接生成图片。很多时候你会发现，靠 prompting 把图调对，比直接手动修改更难。
- 用 Dropbox 同步 Overleaf，这样你在本地生成的图会自动同步到 Overleaf，不用每次手动拖拽上传。这会节省大量时间。设置方法见 [Overleaf-Dropbox sync](https://www.overleaf.com/learn/how-to/Dropbox_Synchronization)。
