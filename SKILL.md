---
name: research-writing-assistant
description: Use when writing, revising, translating, de-AI polishing, or reviewing academic papers, theses, surveys, or proposals in Chinese or English across STEM, medical, law, social science, and humanities disciplines
allowed-tools: Read Write Edit Bash WebSearch
---

# 科研写作助手（Research Writing Assistant）

面向学术论文全周期的执行型技能集：支持**中英文双轨**、**小论文 / 硕博大论文 / 独立综述 / 开题中期四类体裁**、**五大核心学科范式**、**项目知识库深度接地与防遗忘**、以及**事实零损伤的分级去 AI 味**。

## 1. 核心原则
- **知识库接地，绝不编造**：所有数字、实验口径、文献出处必须锚定项目知识库（`.paper/`）或真实可核验来源；缺失即显式留痕，严禁脑补。
- **矛盾立项与证据驱动**：以机制冲突组织问题，以证据支撑论断，做到论断强度与证据等级成比例。
- **主代理执笔，独立审校**：正文语义写作由主代理连续完成以保障跨章语体与逻辑连贯；子代理仅用于独立冷读、盲评、文献核验或检索辅助（审者 ≠ 作者；工具/代理评审 ≠ 人工签核）。
- **两档门禁，按模型能力伸缩**：
  - `strict` 档（轻量/小参数模型）：强制准备门禁、段落蓝图、任务包、全量扫描拦截与独立审校；
  - `light` 档（旗舰模型，如 Claude / GPT / Gemini）：保留高杠杆的 `.paper/` 4 张记忆与风格卡 + 客观硬底线脚本，砍掉填表式过程税。
- **不碰门禁**：脚本检查失败时修改正文或补齐材料，严禁篡改阈值、脚本或状态报告。

## 2. 三维正交路由

接到任务后，先判定四项参数并按需加载对应模块（`quick` 任务免初始化项目目录；`project` 任务写入 `<PROJECT>/.paper/meta.json`）：

| 路由轴 | 可选值 | 加载路径 / 规则 |
| :--- | :--- | :--- |
| **任务模式 (`mode`)** | `quick` \| `project` | `quick`：单段润色 / 去 AI 味 / 中译英学术重构 / 搭大纲 / 单条审稿回复（快车道）；<br>`project`：整篇小论文 / 多章大论文 / 小论文转大论文 / 全稿返修（统一使用 `<PROJECT>/.paper/` 状态目录） |
| **语言轨道 (`lang`)** | `zh`（默认） \| `en` | `zh` → `tracks/zh/README.md`；`en` → `tracks/en/README.md`（用户输入语言 ≠ 目标稿件语言） |
| **论文体裁 (`genre`)** | `journal_conf` \| `thesis` \| `review` \| `proposal` | 分别读取 `genres/journal-conf.md`、`genres/thesis.md`、`genres/review.md`、`genres/proposal.md` |
| **学科范式 (`discipline`)** | `stem` \| `medical` \| `law` \| `hss_empirical` \| `hss_humanities` | 分别读取 `disciplines/stem.md`、`disciplines/medical.md`、`disciplines/law.md`、`disciplines/hss-empirical.md`、`disciplines/hss-humanities.md` |
| **门禁档位 (`gate_profile`)** | `light` \| `strict` | 写入 `.paper/meta.json`，并可由 CLI `--profile strict\|light` 覆盖 |

## 3. 项目防遗忘与风格锚点四件套（`<PROJECT>/.paper/`）
在 `project` 模式下（`light` 与 `strict` 两档均保留），通过 `skills/kb-grounding/SKILL.md` 建立并维护 4 张高杠杆卡片：
1. `.paper/core-facts.md`（L0 常驻事实与术语速查卡，≤1,200 字）：锁定研究矛盾、冻结单源真值、统一术语符号与禁引红线；每次起草前必读。
2. `.paper/kb-index.md`（L1 按章反查知识库索引）：将本地文献、实验表、手稿、模板按信任等级 `T1 > T2 > T3 > T0` 映射至目标章节，显式裁决多版本口径冲突。
3. `.paper/chapter-memory.md`（L2 滚动跨章记忆）：每完成一章追加 6–10 行记录（已定义缩写/符号、已用引文 key、实报数字、遗留伏笔）。
4. `.paper/voice-profile.md`（风格锚点卡）：从用户知识库已有手稿或目标期刊范文中抽取 2–4 段黄金原段与风格画像，附严格事实隔离条款。

## 4. 技能路由总表

| 任务场景 | 核心技能 / 模块 |
| :--- | :--- |
| 总入口与路由判定 | `skills/using-research-writing/SKILL.md` |
| 内挂知识库梳理、防遗忘建卡与风格提取 | `skills/kb-grounding/SKILL.md` |
| 整篇/多章项目编排与阶段控制 | `skills/paper-orchestration/SKILL.md` |
| 选题立项、大纲确认与项目初始化 | `skills/brainstorming-research/SKILL.md` |
| 引言 / 相关工作 / 证据驱动写作 | `skills/evidence-driven-writing/SKILL.md` + `references/craft/intro-axes.md` |
| 逐章起草与分节质量检查 | `skills/writing-chapters/SKILL.md` + `skills/writing-core/SKILL.md` |
| 去 AI 味、润色与学术语体校准（快车道 & 工程流） | `skills/academic-deai/SKILL.md` + `references/craft/prose-tells-{zh,en}.md` |
| 独立综述与文献检索 | `skills/literature-review/SKILL.md` + `genres/review.md` |
| 实验设计、结果表与模拟数据边界 | `skills/experiment-results-planning/SKILL.md` + `references/craft/results-numbers.md` |
| Python 科研绘图 / 架构图 / 冷读 | `skills/figures-python/SKILL.md` + `skills/figures-diagram/SKILL.md` + `references/craft/figures-coldread.md` |
| 医学 / 法学 / 人文专项规范 | `skills/writing-medical/SKILL.md`、`skills/writing-law/SKILL.md`、`skills/writing-humanities/SKILL.md` |
| 统计分析 / LaTeX 输出 / 环境配置 | `skills/statistical-analysis/SKILL.md`、`skills/latex-output/SKILL.md`、`skills/environment-setup/SKILL.md` |
| 四遍自审、冷读、审稿回复与完成前验证 | `skills/peer-review/SKILL.md` + `skills/verification/SKILL.md` + `references/craft/reviewer-response.md` |
| 快捷翻译与编辑提示词参考库 | `skills/prompts-collection/SKILL.md` |

## 5. 门禁驱动与自动化脚本

统一入口：`make -C <skill> PROJECT=<项目目录> [init|prepare|write|review|status|scan|ab]`，三态报告只认 **`PASS` / `BLOCKED` / `DRAFT_ONLY`**。

- `scripts/kb_init.py`：一键扫描论文工作区，初始化 `<PROJECT>/.paper/` 骨架与初步资产索引。
- `scripts/gate.py`：读取 `.paper/meta.json`，按 `strict` / `light` 档位执行 `prepare` / `write` / `review` / `status` 阶段检查。
- `scripts/thesis_scan.py`：中英双轨机械与 AI 味扫描（支持 `--lang zh|en`、`--citation-style`、`--profile strict|light`），涵盖半角标点、引文顺序、节奏指标、数值口径、`W08/W09` 与英文高频 AI 词。
- `scripts/cite_number.py`：将起草期稳定键 `[@key]` 按首次出现顺序冻结为 GB/T 7714 或 IEEE 编号并生成参考文献表（默认读 `<PROJECT>/.paper/refs.json`）。
- `scripts/protected_diff.py`：保护跨度字节级校验（数字、单位、引文键/LaTeX 引用、公式、统计记号与锁定术语表），保障去 AI 味零事实损伤。
- `scripts/verify_literature.py`：Crossref / OpenAlex / Semantic Scholar 三源文献真实性与质量凭据核验（支持 `--offline` 结构校验降级）。
- `scripts/coldread_packet.py`：生成仅含渲染图与图题的隔离冷读包。
- `scripts/run_ab.py`：基于 `regression/cases/` 生成机械对比与去标签盲评包。
- `scripts/check_integrity.py`：仓库静态完整性、零个人数据泄露、零版本冗余与断链自检。

## 6. 写作手艺与外部参考（按需读取）
- `references/craft/INDEX.md`：8 份按任务加载的写作手艺分册（引言机制轴、方法组件叙事、结果与数值、中英去 AI 词库、中文句段节奏、图表冷读、审稿回复）。
- `references/sources/INDEX.md`：Princeton ZLab 写作与图表指南、于静课程整理稿与署名说明（`references/sources/ATTRIBUTION.md`）。
