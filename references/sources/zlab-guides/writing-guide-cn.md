> Source: https://github.com/zlab-princeton-internal/writing-guide (`README_CN.md`)
> Author: Zhuang Liu / Zhuang Liu Lab @ Princeton University
> License: CC-BY-4.0

# Writing Guide

Zhuang Liu Lab @ Princeton University · By [Zhuang Liu](https://liuzhuang13.github.io/)

[English Version](writing-guide-en.md)

**相关**: [Figure Guide](figure-guide-cn.md)

> 本指南最初是写给我们组内成员的。欢迎其他人参考或改编使用。

好的写作能让论文的贡献更好地传达给学术社区，因为它让读者清楚地看到你要说的东西。读者对工作的理解和使用程度，常常因此有天壤之别。你已经在项目上投入了数月的心血，花时间提升写作质量是完全值得的。

这份 guide 是写给人读的。写作本身就是一种思考：决定说什么、怎么说，锻炼的是批判性思维和清晰表达的能力。希望这份 guide 能帮你更注重细节、更享受写作的过程，并培养自己的判断力。AI 无法替代人在写作过程中的成长。

这里的任何一条规则你都可以打破，相信你自己的判断。

建议在开始写作前通读本指南，争取一次做对。如果等初稿写完才开始对照修改，要花上几天，而不是几个小时。

## **总体原则**

这些是写作的总体原则，后面各节给出更具体的规则。

**G.1** **始终记住你是在为读者写作，不是为自己写。** 这是总的指导原则。你应该让读者感到舒适，尽可能轻松地理解论文内容。下面大部分要求都是为了这个目的。一个直接的推论：

* **不要使用专业术语或引入新术语，除非*绝对*必要。** 这会让读者每次都需要解码。大多数好论文只有一个新术语（如 Transformer、ResNet）。


**G.2** **务必非常清楚地说明你最重要的贡献是什么。** 要非常明确和简洁地说出来，不要让读者去猜测或解析。这通常应该能用 2-3 句话描述清楚。你不一定需要在 introduction 末尾列贡献清单，但要在 abstract 和 introduction 中以明确、有结构的方式讨论，并在其他地方多次重复/换述。


**G.3** **讲一个有矛盾的故事。** 好的论文像一个故事，而好故事都需要矛盾冲突。在 motivation 部分（abstract 和 introduction），先把一个读者无法回避的矛盾建立起来：现有方法在关键地方不够用，两个目标看起来无法同时满足，或者一个普遍的认识和证据对不上。让读者感到这个矛盾绕不过去，必须有一方让步。然后再告诉读者你的解决方案是什么。例子参考 [ConvNeXt](https://arxiv.org/abs/2201.03545)、[DyT](https://arxiv.org/abs/2503.10622) 和 [Rethinking Pruning](https://arxiv.org/abs/1810.05270)。


**G.4** **确保你的大部分实验是支撑核心贡献的证据，而不是其他"有趣"的分析或现象。** 确保实验足够有力，能让读者信服你的核心贡献和发现。这通常意味着覆盖多种数据集/设置、与所有关键 baseline 的比较，全部都为了支撑核心 claims。


**G.5** **不要 overclaim。** 我们接受"较小"的贡献，但不接受夸大的 claims。不确定时，倾向严谨。这有时意味着需要给结论加上适当的限定条件。


## **结构**

**S.1** **每个段落应围绕一个要点，读者应能毫不费力地用一句话总结每个段落。** 做不到就拆分。


**S.2** 大多数段落在单栏格式下应为 5-8 行，双栏格式下最多约 14 行（不含引用）。段落少于 3 行则合并到其他段落。


**S.3** Abstract 控制在 18 行以内（单栏格式），越短往往越好。[这篇论文](https://arxiv.org/pdf/2403.08632) 只有 10 行。


**S.4** **不要在 introduction 中放方法层面的细节。** Introduction 应传达高层次的问题、动机和贡献。具体使用哪个数据版本、哪个工具、哪些超参数，属于方法部分。如果读者需要你尚未介绍的背景才能理解 intro 中的某个表述，就把它移到后面。


**S.5** 确保核心贡献部分（如方法、benchmark 构建过程或实验分析，取决于你声称的贡献是什么）的 section/subsection 有足够的篇幅和细节。毕竟这是你的核心贡献，除非你想强调你没做太多（简洁性）。


**S.6** 多展示 failure cases，尤其是 VLM、VQA、generation 类工作。可以放 appendix，空间够也可以放正文。failure cases 能帮读者看清方法实际做了什么、在哪里会失效，这让你的贡献对读者更有用。


**S.7** 明确讨论工作的 limitations。


**S.8** 推荐默认把 related work 放在 conclusion 之前，而不是 introduction 后面。大多数情况下，这样能保留从 introduction 到 method 的 motivation flow，不打断叙事。只有当读者确实需要先了解这些背景时，才把它放在 introduction 之后；通常这些背景可以放进 introduction 里。例子参考 [ConvNeXt](https://arxiv.org/abs/2201.03545)，related work 放在了论文末尾。


**S.9** related work 不要太长：通常 2-3 个扎实的段落（不含引用 6-8 行），最多 4 段。每个话题用 `\paragraph{}` 开头，不要用 subsection。


**S.10** **Conclusion 必须超越 abstract。** 你可以简要重述关键结果，但 conclusion 必须包含 abstract 中没有的 implications、interpretation 或前瞻性讨论。仅仅复述 abstract 的 conclusion 是浪费空间。考虑使用 "Conclusion and Discussion" 作为 section 标题，这自然引导更深入的思考，也能避免沦为单纯的总结。


**S.11** 方法和分析部分可以考虑用简短、具体的标题。"Introduction"、"Related Work"、"Experiments" 这类标准标题没问题。方法和分析部分可以考虑用一个问题，或者一句简短描述你做了什么，代替笼统的标签，例如 [DyT](https://arxiv.org/abs/2503.10622) 里的 "What Do Normalization Layers Do?"，或 [ConvNeXt](https://arxiv.org/abs/2201.03545) 里的 "Modernizing a ConvNet: a Roadmap"。


**S.12** 不要使用 subsubsection，也不要有只包含一个 subsection 的 section。孤零零的 subsection 没有意义：要么去掉 subsection 标题把内容直接合并进 section，要么至少再加一个 subsection。


## **语言**

**L.1** **只要不丢失意思，能删减或缩短的词和短语都删掉，例如 "xx is a method that does ..." → "xx does ..."，或者 "in order to" → "to"。**


**L.2** **不要用客观上的好词来描述你的贡献，如 novel、critical、great。** 这并不会提升读者对工作的评价。可以使用 new、comprehensive 等词（如果适用）。


**L.3** **不能有任何语法/拼写错误/typo，包括 caption。** caption 对读者非常重要，且经常有最后时刻的修改，编辑后请再次检查。用 Grammarly 和 [LLM 使用](#llm-使用)一节里的方法检查。


**L.4** 长短句混合使用。不要过度使用 "which"、"that"、"and"、"xxing"（如 highlighting、demonstrating）。这种情况下可以另起一句。


**L.5** 不要在没有引用的情况下声称什么是 "commonly assumed" 或 "widely believed"。没有引用，读者就无从核实这个假设是否真的存在。要么给出确立该假设的引用，要么改写以避免该说法。


**L.6** 避免 AI 味重的套话词汇，例如 delve、underscore。改用平实、具体的词。


**L.7** 每个 section 内使用统一的一般现在时。Related work 部分可以选择用过去时（但一般现在时也可以）。


**L.8** 不要使用缩写形式（isn't => is not, don't => do not）。


**L.9** 缩写第一次出现时必须写全称。不要假设读者知道它是什么，除非它带有对某篇特定前作的引用。


**L.10** 正确使用 "i.e."（也就是说）和 "e.g."（例如），不要混用。两个字母后面都要加句点，后面再跟一个逗号，例如 "e.g., ImageNet"。


## **格式**

**F.1** **写作要保持一致。**

* "e.g." 要么用斜体要么不用，全文统一。
* 不要交替使用短破折号和长破折号。
* 不要一处写 "GPT-6"，另一处写 "GPT 6"；也不要一处写 "pre-training"，另一处写 "pretraining"。


**F.2** 论文中不要出现超过少量破折号（--- 或 --），除非绝对必要。如果 AI 写了破折号，务必删除。


**F.3** 只在必要的地方用粗体，粗体很容易用多，例如为了强调把整句加粗，或者在一段里加粗好几个短语。粗体太多，就没有哪处是突出的了。


**F.4** 只在需要的地方大写首字母：句首、标题和专有名词。其他地方不要大写，例如破折号（—）、冒号（:）、列表编号后面的文字，以及表头和图里的标签。太多大写字母看起来很乱。


**F.5** 段落标题推荐用 `\renewcommand{\paragraph}[1]{\vspace{1.25mm}\noindent\textbf{#1}}`（来自 [MAE](https://arxiv.org/abs/2111.06377)），间距更顺；并且只大写第一个词，例如 "Mask sampling strategy."。格式全文保持一致。


**F.6** 使用合适的精度。绝大多数情况下，81.23% 是不必要的，写 81.2% 即可。


**F.7** 数字要么放在数学环境中（`$82.8$`），要么不放（`82.8`），但要保持一致。表格里和正文里可以各用一种，只要各自全文一致。


## **排版**

这些等内容定稿后再处理，因为之前的改动可能会让排版变动。

**LA.1** **不要有 widow line 或 widow paragraph。** Widow line 指段落最后一行只有 1-3 个词，把段落稍微压短就能去掉。Widow paragraph 指段落最后一行单独跑到下一页或下一栏，改写一下把它拉回来，或者把更多文字推过去。`\usepackage{microtype}` 会有帮助。


**LA.2** 写作过程中，不要为了页数限制压缩内容。页数问题留到最后 24 小时再处理。在那之前，让论文保持不拥挤、读起来轻松。


**LA.3** 确保每个图/表放在最容易阅读的位置，考虑描述它的文字位置，通常紧接在对应实验设置的文字下方。


**LA.4** LaTeX 自动排版之后，检查段落周围的间距。在页面末尾，或者图和 caption 附近，自动排版可能留下一大块空白，也可能挤得太紧。需要手动调整，例如挪动图的位置或调整 `\vspace`，但不要违反会议的格式规定。


## **图表**

图表非常重要，所以单独有一份指南。请参考 [Figure & Table Guide](figure-guide-cn.md)，涵盖字体、格式、视觉风格、排版、plot 等。


## **引用**

**C.1** **确保所有引用精准，即引用与你所说的内容相关，且比你未引用的更相关。**


**C.2** **核实每一条参考文献。** 它必须是真实存在的论文，标题、作者、年份都对，而且确实是你要引的那篇，因为两篇论文可能用同一个方法名（例如 XXGPT）。不要不经核实就用 LLM 生成的 bib 条目。


**C.3** 作为参考，我们大多数论文有 60 篇以上的参考文献，主流方向的论文常常有 90 篇以上。引用全面，是为了给前人的工作应有的功劳，也帮读者看清你的贡献在领域里处于什么位置。


**C.4** 引用密度要健康：不要太多也不要太少，不要某些地方过密而其他地方过疏。


**C.5** **确保正确使用 \\citet 和 \\citep：**
* **\\citep** = 引用不是句子成分。"...as shown in prior work \\citep{tong2024}" 渲染为 "...as shown in prior work (Tong et al., 2024)"
* **\\citet** = 引用是句子成分。"\\citet{tong2024} show that..." 渲染为 "Tong et al. (2024) show that..."
* 简单测试：去掉引用后句子语法仍完整，用 \\citep；去掉后句子不通，用 \\citet。


**C.6** **参考文献格式遵循以下规则**（也就是你的 `.bib` 条目），让参考文献列表整洁、好读：

* 会议如 CVPR、ICML，只用 4 字母缩写，不写全称。
* 所有条目删除 page/volume 等信息。
* 会议论文用 @inproceedings，arXiv 用 @article。
* 检查论文是否有正式发表版本。如果有，在 .bib 中使用发表版本而非 arXiv 版本。
* 从 Google Scholar 获取 BibTeX entry（最接近我们的格式），再按上面规则修改。避免从 arXiv 或 Semantic Scholar 直接拿，它们的格式不统一。

其他拿不准的格式问题，可以看看 [Dataset Bias](https://arxiv.org/pdf/2403.08632) 和 [MAE](https://arxiv.org/abs/2111.06377) 是怎么做的。MAE 覆盖的情况很全，图表也很多。


**C.7** 不要有重复的参考文献条目。这比你想象的更容易发生。


**C.8** 确保引用和正文之间有空格。即使你已经注意了，也很容易遗漏。


**C.9** 多篇引用按时间顺序排列（A et al. 2023; B et al. 2025）。


**C.10** 引用颜色使用柔和色调（不要红色、粉色或浅绿色），例如 [MAE](https://arxiv.org/abs/2111.06377) 用的蓝色：

```latex
\usepackage{xcolor}
\usepackage[pagebackref=false, breaklinks=true, colorlinks,
            citecolor=citecolor, linkcolor=linkcolor, bookmarks=false]{hyperref}
\definecolor{citecolor}{HTML}{0071BC} % 引用链接
\definecolor{linkcolor}{HTML}{ED1C24} % 内部链接（ref、TOC 等）
```


## **Appendix**

**AP.1** **对 appendix 采用与正文相同的写作和排版标准。** 本指南中的所有规则（排版、图表、格式、段落结构）同样适用。


**AP.2** **不要出现一页只有一个小图或小表、其余大片空白的情况。** 附录里图表多、文字少，LaTeX 自动排版很容易排出这种页面。要么让图表填满整页，要么手动调整排版（例如合并图表、加文字或调整大小）。


**AP.3** 考虑在 section 边界使用 `\newpage` 来隔离排版影响。图表密集的 appendix 中移动一个图经常导致后续页面连锁排版问题。`\newpage` 可以防止这种连锁，但如果会导致前一页超过一半是空白，就不要用。


**AP.4** 检查正文里提到的附录内容（例如 "see Appendix B"）确实存在，并且正文里改过的数字和名称，附录里也跟着改了。


**AP.5** 每个 section/subsection 都要有文字说明，不能只有一个表格或图。


**AP.6** Appendix 的段落不能全是 1–3 行。将相关内容合并为实质性段落。可以比正文短一些，但仍应是真正的段落。


**AP.7** 如果 appendix 较长（>5 页），在开头添加目录。使用 `\minitoc` 或手动列表配合 `\hyperref` 链接到各 appendix section。


**AP.8** 推荐在附录开头用 `\section*{\Large Appendix}`，并且叫它 "Appendix"，不要叫 "supplementary materials"。


## **项目设置**

**P.1** **推荐把 Overleaf 项目和 Dropbox 同步（并使用 Dropbox 桌面版）。** 这样你在本地保存的图会自动出现在 Overleaf 里，不用手动上传。Overleaf 宕机时也有一份备份。


**P.2** 推荐只用一个 .tex 文件，命名为 `main.tex`（不要拆成 abstract.tex、intro.tex 等），这样搜索和浏览整篇论文都方便很多。即使是特别长或特别复杂的表格，也建议留在主文件里。


**P.3** 方法名和缩写名使用 LaTeX command，因为后续可能需要修改，例如 `\newcommand{\method}{MethodName\xspace}`（配合 `\usepackage{xspace}`，后面会自动补空格）。


**P.4** 从 Overleaf 项目中删掉过时文件（旧图片、没用的 `.tex` 和 `.bib` 文件、`paper_v2.tex` 或 `submission_icml.tex` 这类旧版本、`rebuttal.tex` 等），免得协作者搞混，或者不小心改了旧文件。需要的话先本地备份。


**P.5** 在浏览器上安装 Grammarly 扩展，并确保它在 Overleaf 上正常检查语法/拼写。


## **LLM 使用**

**LLM.1** **推荐不要让 LLM 或 coding agent（例如 Claude Code、Codex）直接改你的文字。** 让它们给建议，例如"Please propose revision suggestions minimally/only when very necessary"，再由你自己判断采纳哪些。


**LLM.2** 投稿前先看清该会议对使用 LLM 的规定。不同会议、甚至同一会议的不同分会规定都不一样，有些要求你说明写论文时怎么用了 LLM。


**LLM.3** 用 coding agent 检查整个论文项目。在论文项目文件夹里打开 coding agent（例如 Claude Code、Codex），让它检查论文。它可以同时读 .tex 源文件和 PDF，找出语法错误、拼写错误、前后不一致，并逐条对照本指南检查。


**LLM.4** 用不止一个强模型或 agent 检查，并且多跑几次（每次开新的 session）。每次运行往往会发现新问题。


## **投稿**

**SUB.1** 会议投稿版的正文要正好占满页数限制，不多一行，也不少一行。arXiv 版不用。


**SUB.2** OpenReview 和 arXiv 上填的摘要要跟 PDF 最终版一致，摘要经常在最后时刻改动。去掉 LaTeX 命令（例如 \\citet{}、\\emph{}、\\methodname{}），并检查数学符号和链接显示正常。


**SUB.3** 删掉 PDF 上所有作者批注（用[实用 LaTeX 命令](#实用-latex-命令)里 `\commentsfalse` 这样的开关可以一次隐藏），以及源文件里所有 LaTeX 注释和没用的文件。论文上了 arXiv 之后，完整的 LaTeX 源文件是公开的。


**SUB.4** 论文被接收后，在 arXiv 的 comments 栏注明会议。


## **代码发布**

**CR.1** 在 README 主页中包含最重要代码的运行命令。


**CR.2** 包含论文标题、机构、作者、arXiv 链接、license、致谢和 bib 引用。论文被接收后补上会议信息。


**CR.3** 论文里的链接（例如指向代码 repo 或项目主页的链接）要能点击，README 要使用规范的 markdown 格式。


**CR.4** 用 coding agent（例如 Claude Code、Codex）优化代码文件组织、命名、repo 命名和 README 结构。


## **传播（Dissemination）**

这非常重要。现在越来越多的人读的是论文之外的材料，而不是论文本身。论文公开时（arXiv 发布 / 录用），准备好以下材料，帮助工作触达更多人。目的是让好的工作被需要它的人看到。不要炒作：炒作违背了我们的总原则（G.1），写作是为了读者。

**D.1** GitHub 代码发布。发布代码和模型。见上方 Code Release 部分。

**D.2** Twitter/X thread。用 [Typefully](https://typefully.com/) 起草 thread。第一条可以放一张关键的图、一个 demo，或者 paper 截图（比如首页）。

**D.3** LinkedIn 或其他社交媒体。可以考虑也在 LinkedIn 或其他社交媒体上发布这项工作。

**D.4** Project website 或 blog。做一个 project website、一篇 blog，或两者都做。如果只做一个，通常 blog 更好。blog 还可以分享这项工作背后的故事和你的个人经历。

**D.5** Presentation video。用 PowerPoint 录制一个约 5 分钟的 slides 讲解，上传到 YouTube。这个普遍适合大多数论文。此外也可以做一个短视频，最好展示这项工作的真实 demo。是否适合主要看项目种类。

**D.6** Talks。接受 invited talks，并主动争取去各种 seminar、reading group 等场合介绍你的工作。


## **实用 LaTeX 命令**

```latex
% 更细致的字距调整，可以消掉一部分 widow line
\usepackage{microtype}

% 方法名（\xspace 会自动在后面补空格）
\usepackage{xspace}
\newcommand{\method}{MethodName\xspace}

% 引用和链接颜色
\usepackage{xcolor}
\usepackage[pagebackref=false, breaklinks=true, colorlinks,
            citecolor=citecolor, linkcolor=linkcolor, bookmarks=false]{hyperref}
\definecolor{citecolor}{HTML}{0071BC} % 引用链接
\definecolor{linkcolor}{HTML}{ED1C24} % 内部链接（ref、TOC 等）

% URL 换行
\usepackage{url}
\def\UrlBreaks{\do\/\do-}

% 段落标题：加粗、与正文同一行、前面只空一小段
\renewcommand{\paragraph}[1]{\vspace{1.25mm}\noindent\textbf{#1}}

% 作者批注；把 \commentstrue 改成 \commentsfalse 即可隐藏全部批注
\newif\ifcomments \commentstrue
\newcommand{\ab}[1]{\ifcomments{\color{orange}[AB: #1]}\fi}
```

---


## 致谢

本指南中的很多要点受以下资料启发，或直接取自其中。感谢作者们的分享，我也强烈推荐大家完整阅读这些资料。

- Simon Peyton Jones, [How to Write a Great Research Paper](https://www.microsoft.com/en-us/research/academic-program/write-great-research-paper/)
- Bill Freeman, How to Write a Good CVPR Submission（[slides](https://billf.mit.edu/wp-content/uploads/2014/02/cvprPapers.pdf)，[CVPR 2018 talk](https://youtu.be/MKUCz_3Ee0A?t=288)）
- Jitendra Malik, How to Write a Good Paper（[slides](https://deviparikh.com/citizenofcvpr/static/slides/malik_write_good_paper.pdf)，[CVPR 2018 talk](https://www.youtube.com/watch?v=imEtTnQKt4M)）
- Jia-Bin Huang, [Research 101: Paper Writing with LaTeX](https://www.slideshare.net/slideshow/research-101-paper-writing-with-latex/72377683)
- Andrej Karpathy, [A Survival Guide to a PhD](http://karpathy.github.io/2016/09/07/phd/)

---


## TODO

- **添加更多示例**：为更多规则添加正反示例（可折叠）。
- **Dissemination 示例**：为 Dissemination 部分（D.*）补充好的 example，尤其是好的 blog、好的 Twitter/X thread、好的 project website。等成熟之后，考虑把 Dissemination 单独分出一个文档。
