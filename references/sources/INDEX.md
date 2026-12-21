# 外部来源索引（按需加载）

本目录保留经典学术写作方法论原文与示例，**不整目录注入上下文**，按任务需要精准读取对应文件。

## 1. Princeton ZLab / Zhuang Liu 写作与图表指南（CC-BY-4.0）
路径：`zlab-guides/`
- `writing-guide-cn.md` / `writing-guide-en.md`：79 条编号规则 G.1–D.6（为读者写作、贡献清晰、以矛盾组织叙事、实验服务核心论断、不夸大）。
- `figure-guide-cn.md` / `figure-guide-en.md`：FG.1–FG.10（图自明、图题承载结论、字号比例）。
- `examples/`：34 组 good/bad 对照（LaTeX 表、图表排版、字号演示）。

## 2. 于静《科研与英文学术论文写作指南》课堂整理（L00–L12）
路径：`yujing-lectures/`
- `lecture-02-conception-and-title.md` 立意与标题；`03` 摘要与引言；`04` 相关工作与方法；`05` 实验结论参考文献；`06` 动机图；`07/08` 框架图；`09` 简洁严谨；`10` 术语符号图表引用；`11` 创新角度；`12` 文献检索与综述。

## 按任务加载路由

| 任务 | 推荐加载 |
| :--- | :--- |
| 立意 / 引言 / 综述 | `yujing-lectures/lecture-02,03,04,12` + `zlab-guides/writing-guide-*` (G.1–G.5) + `references/craft/intro-axes.md` |
| 方法章节 | `yujing-lectures/lecture-04` + `tracks/en/guides/methodology-guide.md` + `references/craft/methods-component.md` |
| 结果 / 讨论 / 结论 | `yujing-lectures/lecture-05` + `tracks/en/guides/analysis-discussion-guide.md` + `references/craft/results-numbers.md` |
| 图表设计与冷读 | `zlab-guides/figure-guide-*` + `zlab-guides/examples/` + `references/craft/figures-coldread.md` |
| 去 AI 味与语体校准 | `skills/academic-deai/SKILL.md` + `references/craft/prose-tells-{zh,en}.md` + `references/craft/rhythm-zh.md` |
| 文献检索与验真 | `scripts/scholar_search.py` + `scripts/verify_literature.py` + `skills/evidence-driven-writing/SKILL.md` |
