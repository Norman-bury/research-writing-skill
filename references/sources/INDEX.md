# 外部来源镜像索引（L3，按需加载）

本目录镜像外部写作手艺原文，**保留原文不改写**，仅建索引与署名。使用时按任务加载对应文件，不要整目录注入上下文。

## 1. Princeton ZLab / Zhuang Liu 写作与图表指南（CC-BY-4.0）
路径：`zlab-guides/`
- `writing-guide-cn.md` / `writing-guide-en.md`：79 条编号规则 G.1–D.6。核心：G.1 为读者写作；G.2 贡献 2–3 句说清；G.3 讲一个有矛盾的故事；G.4 实验只支撑核心 claim；G.5 不 overclaim。
- `figure-guide-cn.md` / `figure-guide-en.md`：FG.1–FG.10，图自明、caption 承载 claim、字号比例。
- `examples/`：34 组 good/bad 对照（LaTeX 表、HTML 图、字号演示）。写图表或评审图表时加载对应例。
署名见 `ATTRIBUTION.md`。

## 2. 于静《科研与英文学术论文写作指南》课堂整理（L00–L12）
路径：`yujing-lectures/`
- `lecture-02-conception-and-title.md` 立意与标题；`03` 摘要与引言；`04` 相关工作与方法；`05` 实验结论参考文献；`06` motivation 图；`07/08` 框架图；`09` 简洁严谨；`10` 术语符号图表引用；`11` 创新角度；`12` 找文献与综述。
- 起草对应章节前读对应讲次原文，不要用记忆替代worked examples。

## 3. doubao-academic-writing（用户提供的 zip，中文/英文双轨）
路径：`doubao-academic-writing/`
- `paper-write-zh/`、`paper-write-en/`：Makefile 驱动的阶段机（prepare→write→deliver），三态 PASS/BLOCKED/DRAFT_ONLY，"不碰门禁、不派子代理代写正文"。
- `subskill/`（en）与 `references/`（zh）：methodology / literature-review / analysis-discussion / conclusion / integration-review / theoretical-framework / verification 各指南；zh 侧 stem/hss 学科分支。
- `scripts/verify_literature.py`：文献真实性 A/B 分级核验（title/author/doi）；`check_draft.py`、`check_prepare.py`：正文与准备门禁。
- 本仓库的 `Makefile` + `scripts/gate.py` 借鉴其"状态即文件、只认 make、三态报告"机制，但交付改为本地 md/docx，不依赖飞书。

## 加载路由
| 任务 | 加载 |
|---|---|
| 立意/引言/综述 | yujing 02/03/04/12 + zlab writing G.1–G.5 + craft/intro-axes.md |
| 方法 | yujing 04 + doubao methodology-guide + craft/methods-component.md |
| 结果/讨论/结论 | yujing 05 + doubao analysis-discussion/conclusion + craft/results-numbers.md |
| 图表 | zlab figure-guide + examples + craft/figures-coldread.md |
| 语言/去AI味 | craft/prose-tells-zh.md 或 prose-tells-en.md + craft/rhythm-zh.md |
| 文献核验 | doubao verify_literature.py + evidence-driven-writing |
