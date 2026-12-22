---
name: experiment-and-stats
description: Use when designing experiments, mapping T1 empirical tables to research claims, selecting and reporting statistical tests with effect sizes and confidence intervals, or verifying result tables and boundaries across empirical disciplines
allowed-tools: Read Write Edit Bash
---

# 实验设计、实证溯源与统计报告（Experiment & Statistics）

本技能统一负责理工、医学与社科实证论文的**实验方案规划、一手数据（`T1`）溯源核验、统计检验选择与结果表述校准**。所有产出锚定 `<PROJECT>/.paper/`，绝不混入未核实的占位数字。

> 报数段落骨架、百分点差与论断强度阶梯详见 `references/craft/results-numbers.md`；医学研究同步加载 `disciplines/medical.md`（CONSORT/STROBE/PRISMA/STARD/CARE/ARRIVE）；社科实证同步加载 `disciplines/hss-empirical.md`。

## 1. 真实数据 vs 规划数据硬边界（诚实红线）

1. **一手 `T1` 优先**：只要工作区 `.paper/kb-index.md` 存在真实实验表、原始日志、混淆矩阵或源码输出，所有表格、图表与正文数字必须严格溯源至 `T1` 原件，并与 `.paper/core-facts.md` 一致。
2. **禁止脑补缺失实验**：若某项对比、消融、多场景/多台站验证或标准差尚未实跑，**严禁编造看似合理的数字**；在方案规划阶段必须显式标注 `[PLANNING DATA]` 或 `[待实测补齐]`，并在提交前彻底清零。
3. **协议边界透明交代**：不同窗口长度、不同样本划分、不同数据集或不同硬件条件下的指标不可混排成同一排名表；若存在多协议对照，必须在表注与正文中明确隔离协议边界。
4. **方法-实验可追溯矩阵**：每项核心实验/消融必须对应方法章的一项具体设计假设，实验章用简短回指展开检验（“针对第 3.x 节引入的……，表 4.x 检验其……”），避免把方法章原理整段重述。

## 2. 统计检验选择速查

| 比较/分析目标 | 正态分布 / 参数条件满足 | 非正态 / 等级 / 小样本 | 二分类 / 频数数据 |
| :--- | :--- | :--- | :--- |
| **独立两组比较** | 独立样本 $t$ 检验（方差不齐用 Welch $t$ 检验） | Mann-Whitney $U$ 检验 | 卡方检验 / Fisher 精确检验 |
| **配对两组比较** | 配对样本 $t$ 检验 | Wilcoxon 符号秩检验 | McNemar 检验 |
| **独立三组及以上** | 单因素 ANOVA + 事后多重比较（Tukey HSD / Bonferroni） | Kruskal-Wallis 检验 + Dunn 校正 | 行×列卡方 / 精确检验 |
| **重复测量三组及以上** | 重复测量 ANOVA（检验球形假设） | Friedman 检验 | Cochran's $Q$ 检验 |
| **相关性与回归** | Pearson 相关 / 线性回归（核验残差正态与同方差） | Spearman 秩相关 / 稳健回归 | Logistic / Cox 回归 |

- **前提假设必检**：参数检验前核查正态性（如 Shapiro-Wilk）与方差齐性（Levene），并在方法/实验设置中交代检验工具与多重比较校正方法（Holm-Bonferroni / FDR）。

## 3. 统计报告硬规范（杜绝裸 $p$ 值与滥写“显著”）

1. **效应量 + 95% CI + 精确 $p$ 值三件套**：
   - 不得只报 `p < 0.05`；必须同步报告**效应量**（如 Cohen's $d$、偏 $\eta_p^2$、$r$、$R^2$、OR/HR/RR）、**95% 置信区间（95% CI）**与精确 $p$ 值（如 $p = 0.014$，仅极小时写 $p < 0.001$）。
2. **无统计检验严禁写“显著 / significantly”**：
   - 仅对比均值或单次运行结果高低时，改用“高于/低于/明显优于/降低 X 个百分点”；只有完成了正式假设检验或非重叠置信区间校验时才允许使用“统计显著”。
3. **严守百分点差 vs 相对百分比**：
   - 指标从 `80.0%` 升至 `84.0%`，写“提高 `4.0` 个百分点”或“相对提高 `5.0%`”，严禁笼统写成“提高了 `4.0%`”。
4. **统计伦理红线**：拒绝 P-hacking（反复换检验刷显著）、拒绝 HARKing（把事后探索发现写成事前假设）、拒绝挑选性报喜（须报告全部计划基线与负面/失败案例）。

## 4. 三段式结果写作结构（每项主要发现）
1. **发现与精确数字**：核心结论先行，再给精确数字、单位、指标方向与图表编号（不逐格念表格）；
2. **机理归因与条件比较**：区分直接实证证据、有支撑的机理推断与尚待检验的假设；
3. **边界与失败剖析**：坦诚展示反直觉结果、误报/漏报或失效边界，客观界定方法的适用范围。
