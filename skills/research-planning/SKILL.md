---
name: research-planning
description: Use when scoping a paper or thesis project, confirming research questions and chapter outlines, mapping journal papers to thesis chapters, or planning multi-chapter writing workflows
allowed-tools: Read Write Edit
---

# 选题规划、大纲编排与长程推进（Research Planning）

本技能负责 `project` 模式的第 1 阶段：基于 `kb-grounding` 已盘点核实的本地资料与 `.paper/core-facts.md`，完成选题聚焦、章节大纲确认与逐章推进编排，避免边写边改方向或前后章脱节。

> 常用章节结构模板见 `skills/research-planning/references/templates.md` 与 `skills/research-planning/references/chapter-templates.md`；硕博大论文与小论文重组细则见 `genres/thesis.md`。

## 1. 立项澄清与大纲确认（`outline_confirmed`）

在进入正文起草前，先与作者对齐三件核心事项（若本地知识库已有开题报告、小论文或明确计划，直接归纳供确认，不问显而易见的问题）：
1. **核心问题与研究边界**：明确本文要解决的具体科学或工程问题、数据/案例覆盖范围，以及明确不在本文范围内的边界；
2. **体裁与章节骨架**：根据 `meta.json` 的 `genre`（`journal_conf` / `thesis` / `review` / `proposal`）与 `discipline`（理工/医学/法学/社科/人文）确定各章标题、核心任务与预计字数配比；
3. **材料盘点与缺口提示**：对照 `.paper/kb-index.md` 检查每章是否有足够的一手数据、图表与文献支撑；若某章实验未跑完或材料未齐，提前与作者商定推进顺序（如先写材料齐备的章节，缺口处标注待补）。

大纲获作者确认后，在 `<PROJECT>/.paper/meta.json` 将 `"outline_confirmed": true`，并运行 `python3 scripts/rw.py check <PROJECT> --stage prepare` 确认准备阶段门禁为 `PASS`。

## 2. 小论文扩写硕博大论文的重组原则

若本地知识库包含已投或已发的小论文，切忌直接整篇复制粘贴充当大论文一章：
- 明确列出小论文对应到大论文哪些章节（数据、方法、实验或案例），同时说清大论文相比小论文的新增深度（更完整的背景与文献综述、更扎实的机理/数据剖析、新增验证维度或系统落地）；
- 统一全篇符号、术语与实验口径，并冻结到 `.paper/core-facts.md` 与 `.paper/lock-terms.txt`。

## 3. 两档门禁编排与长程推进

| 阶段 | `light` 档（推荐旗舰模型） | `strict` 档（推荐轻量模型） |
| :--- | :--- | :--- |
| **Stage 0 建库** | `rw.py init` + `rw.py audit-kb` + 完善四张卡片 | 同左，并补全 `.paper/source-pool.md` |
| **Stage 1 规划** | 确认大纲并设 `outline_confirmed: true` | 同左，逐章明确段落结构与目标字数 |
| **Stage 2 起草** | 一章一班次起草 → `rw.py check --stage write` → 更新 `.paper/chapter-memory.md` | 同左，且 `thesis_scan` 启用全套单见型 AI 套话硬闸 |
| **Stage 3 审校** | 按需四遍审校与 `academic-deai` 精修 + `rw.py diff` | 强制落盘 `.paper/four-pass-report.md`、冷读包与 `Capability-use audit` |
| **Stage 4 交付** | `rw.py cite` 冻结编号 + DOCX / LaTeX 模板交付 | 同左 + `--submission` 清零占位符 |

### 长程协作硬边界
- **一章一班次**：多章大论文每次只推进一个独立章节；每章完稿后必须更新 `.paper/chapter-memory.md`（6–10 行）与 `.paper/progress.md`，确保跨会话不遗忘前文已定义缩写、符号与数字。
- **正文语义写作由主代理完成**：不把多章正文拆给互不相通的并行子代理各自乱写，避免全篇语体割裂与术语打架；子代理仅用于只读资料检索、独立冷读或图表脚本校验。
