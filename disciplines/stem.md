# 学科范式：理工 / 计算机 / 地球科学 / 工程（STEM）

`discipline: "stem"` 覆盖计算机科学、人工智能、信号处理、地球科学、测绘遥感、物理、材料、土木、机械与控制等理工科研究。

## 1. 论证核心与结构准则
- **机制驱动（Mechanism-First）**：从引言开始即按“物理/数学/系统机制”组织问题与前人路线（配合 `references/craft/intro-axes.md`），而不是按年份或算法缩写罗列。
- **方法可复现性（Component Purpose）**：方法章每个模块必须交代“解决哪个前文痛点 → 输入输出维度/物理量 → 关键公式与设计直觉 → 参数边界”（配合 `references/craft/methods-component.md`）。不把实验结果或研究局限塞进方法章。
- **实验公平性与证据链**：明确数据集来源、划分协议（防止时间序列/空间泄漏）、评价指标定义、基线复现口径、消融实验、敏感性与失效案例分析（配合 `references/craft/results-numbers.md`）。

## 2. 数值、统计与符号纪律
- 严格区分**百分点差（percentage points / pp）**与**相对变化百分比（%）**：例如准确率从 80.0% 升至 88.0% 应写“提高 8.0 个百分点（相对提升 10.0%）”，禁止笼统混写。
- 未开展统计显著性检验（如配对 t 检验、Wilcoxon、Bootstrap CI）时，禁止在结果段滥用“显著优于 / significantly outperforms”，改用“明显高于 / 提升 X 个百分点 / consistently outperforms”。
- 符号唯一性：同一字母不得在同篇论文中承担两个冲突含义（如 $T$ 同时表示窗口长度与温度）；所有矩阵、向量、标量排版格式全文统一，并登记在 `.paper/core-facts.md` 与 `.paper/chapter-memory.md`。

## 3. 引用体例与工具协同
- 中文默认 `gbt7714_numeric`；英文默认 `ieee_numeric`（若目标期刊如地学/生态/NLP 顶会要求作者-年份，则在 `.paper/meta.json` 显式设为 `author_year`）。
- 配套技能：`skills/experiment-results-planning/SKILL.md`、`skills/figures-python/SKILL.md`、`skills/figures-diagram/SKILL.md`、`skills/latex-output/SKILL.md`。
