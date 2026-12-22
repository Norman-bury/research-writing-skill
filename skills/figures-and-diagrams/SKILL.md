---
name: figures-and-diagrams
description: Use when generating reproducible Python data plots, editable vector architecture or workflow diagrams (SVG, Mermaid, TikZ, Draw.io), AI diagram prompts, or blind visual cold-read packets for academic papers
allowed-tools: Read Write Edit Bash
---

# 科研数据图、矢量架构图与盲审冷读（Figures & Diagrams）

本技能统一负责**可复现数据绘图（Python）**、**矢量优先架构/流程图**以及**隔离冷读图审**，告别强行重装全局 conda 环境的旧流程，也告别架构图只能靠栅格生图导致文字畸变的痛点。

> 盲审冷读细则见 `references/craft/figures-coldread.md`；英文图表体例见 `tracks/en/citations/table-figure-guide.md`。

## 1. 运行环境轻量探测（绝不强装全局 Conda）

运行 Python 绘图脚本前，按以下顺序就地探测已有环境，**严禁未经用户许可下载安装 Miniconda 或强制执行 `conda activate research`**：
1. 优先检查项目已有虚拟环境（`.venv/bin/python`、`venv/bin/python`）或当前激活的 `python3`；
2. 快速检测依赖：`python3 -c "import matplotlib, numpy; print('OK')"`；
3. 若缺少绘图包，向用户提供轻量安装建议（如当前虚拟环境下 `pip install matplotlib numpy pandas` 或 `uv run --with matplotlib ...`），在用户确认后再安装。

## 2. 数据结果图：脚本驱动、可复现、锚定 T1 真值

1. **数据零硬编码/零伪造**：绘图脚本直接读取项目 `T1` 原始 CSV/JSON 结果表（若处于前期规划阶段尚无实测数据，图内与文件名必须显式标 `[PLANNING]`，交付前必须替换为实测数据）。
2. **出版级版式底线**：
   - 导出矢量格式优先（`.pdf` / `.svg` 用于 LaTeX 或二次微调），同时输出 **300–600 DPI** 透明/纯白背景 `.png` 供 Word 插入与冷读核验；
   - 使用色盲友好配色（如 Okabe-Ito / ColorBrewer / Viridis），曲线同时区分**颜色 + 线型 + 标记点**，确保黑白打印可辨；
   - 字号按最终单栏（~8.5 cm）或双栏（~17 cm）宽度标定，坐标轴含完整物理量与单位，去除多余上/右边框与非必要网格线；
   - 禁止图内标题与正文图题重复；中文图题自动配齐英文对照图题（学位论文模板常见要求）。

## 3. 架构图、机制图与流程图：**矢量优先（Vector-First）**

学术论文中的模型架构图、技术路线图与实验流程图要求**符号精准、公式无乱码、审稿返修时局部可改**，因此默认优先输出**可编辑矢量源码**，仅在概念示意插画场景下选用 AI 栅格生图：

| 场景 | 首选载体（可编辑、零文字畸变） | 适用说明 |
| :--- | :--- | :--- |
| **技术路线 / 算法流程 / 系统架构** | **原生 SVG / HTML-to-SVG** 或 **Draw.io XML (`.drawio`)** 或 **Mermaid** | 精确控制中文/数学符号、模块对齐与配色，审稿改一处措辞 10 秒重出高清图 |
| **LaTeX 顶会论文架构与数学框图** | **TikZ (`.tex`)** 或 **Python `matplotlib.patches` 矢量 PDF/SVG** | 字体与正文 LaTeX 数学符号完全统一 |
| **概念机理插画 / 场景示意图** | **结构化生图提示词**（供图像生成工具绘制） | 仅用于无需密集公式/精确文字标注的示意图；生成后必须核对无文字乱码与伪造指标 |

无论采用哪种载体，架构图必须严格遵守**三项一致性**：
- 图中所有模块名、张量维度、箭头流向与正文方法章及 `.paper/core-facts.md` 100% 一致；
- 不把废弃旧实现或未在正文出现的模块留在图上；
- 每幅图落盘对应的可编辑源文件（`.py` / `.svg` / `.drawio` / `.tex`），并在 `.paper/kb-index.md` 登记路径。

## 4. 渲染图隔离冷读（Blind Cold-Read）

画完图不能只看代码说“应该没问题”，必须生成仅含渲染图与图题（剥离正文解释）的隔离冷读包：

```bash
python3 scripts/rw.py coldread --paper <PROJECT> --out <PROJECT>/.paper/coldread
```

检查清单：不读正文，只看图与图题，能否在 10 秒内看懂横纵轴/单位、主对比结论、图例含义以及是否存在文字遮挡、截断或编号错位？发现任何视觉缺陷直接改源文件重出图。
