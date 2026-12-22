---
name: research-writing-assistant
description: Use when writing, planning, synthesizing literature, revising, translating, de-AI polishing, or delivering academic papers, theses, surveys, or proposals in Chinese or English across STEM, medical, law, social science, and humanities disciplines
allowed-tools: Read Write Edit Bash WebSearch
---

# 科研写作助手（Research Writing Assistant）

面向现代 AI 代理的跨平台科研写作技能体系：遵循渐进式披露，围绕**全量知识库审计与防遗忘建卡 → 选题规划与大纲编排 → 文献核验与机制轴综合 → 逐章起草与分级去 AI 味 → 整稿审校与改稿返修 → LaTeX/DOCX 模板交付**六大环节构建，支持中英文双轨、四类体裁、五大学科与 `light`/`strict` 两档门禁。

## 1. 核心原则
- **知识库先接地再动笔**：通过全量无截断扫描（`rw.py init` + `rw.py audit-kb`）与零依赖 `.docx`/`.pdf` 文本解析（`rw.py digest`）盘清本地数据、文献、手稿与模板，建立 `.paper/` 四件套（`core-facts.md`、`kb-index.md`、`chapter-memory.md`、`voice-profile.md`），防止长文遗忘与多版本数字冲突。
- **两档门禁，按模型能力伸缩**：
  - `light`（推荐 Claude/GPT/Gemini 等旗舰模型）：保留 `.paper/` 防遗忘与风格四件套及客观硬底线脚本（`python3 scripts/rw.py check`），砍掉繁琐填表税；
  - `strict`（推荐轻量/小参数模型）：启用单见型 AI 套话硬闸，完稿强制要求 `.paper/source-pool.md`、四遍整稿审报告、冷读包与 `Capability-use audit`。
- **一章一班次长程稳态**：状态统一外置为 `<PROJECT>/.paper/` 文件（含机器状态 `.paper/state.json` 与滚动快照 `.paper/snapshots/`），每章完稿更新跨章记忆即可安全开新会话接班。
- **验证真实执行，绝不编造**：严禁编造文献、DOI、法条、实验数字或统计显著性；三态门禁只认 **`PASS` / `BLOCKED` / `DRAFT_ONLY`**，检查未过时修正文或补材料，绝不篡改脚本或阈值。

## 2. 正交路由（按需加载，不堆无关文档）

| 路由轴 | 可选值 | 加载路径 |
| :--- | :--- | :--- |
| **任务模式 (`mode`)** | `quick` \| `project` | `quick`：单段润色/去 AI 味/中英重构/单条回复/单图脚本（零项目摩擦，免建 `.paper/`）；<br>`project`：整篇小论文/硕博大论文/独立综述/开题中期/全稿返修（统一 `<PROJECT>/.paper/`） |
| **语言轨道 (`lang`)** | `zh`（默认） \| `en` | `tracks/zh/README.md` / `tracks/en/README.md`（沟通语言 ≠ 目标稿件语言） |
| **论文体裁 (`genre`)** | `journal_conf` \| `thesis` \| `review` \| `proposal` | `genres/{journal-conf,thesis,review,proposal}.md` |
| **学科范式 (`discipline`)** | `stem` \| `medical` \| `law` \| `hss_empirical` \| `hss_humanities` | `disciplines/{stem,medical,law,hss-empirical,hss-humanities}.md` |
| **门禁档位 (`gate_profile`)** | `light` \| `strict` | 写入 `.paper/meta.json`，支持 `--profile light\|strict` 临时覆盖 |

## 3. 十大模块化技能地图（零路由冲突）

| 分类 | 技能路径 | 职责 |
| :--- | :--- | :--- |
| **总路由** | `skills/using-research-writing/SKILL.md` | `quick`/`project` 分流、正交路由与两档门禁判定 |
| **Stage 0 知识库接地** | `skills/kb-grounding/SKILL.md` | 全库无截断扫描、覆盖率审计（`rw.py audit-kb`）、本地 DOCX/PDF 解析（`rw.py digest`）与防遗忘四件套 |
| **Stage 1 规划编排** | `skills/research-planning/SKILL.md` | 选题界定、章节大纲确认（`outline_confirmed`）、小论文→大论文结构规划与一章一班次接力 |
| **Stage 2 逐章起草** | `skills/writing-chapters/SKILL.md` | 按章精准装载上下文、依据体裁与手艺分册起草、正文污染防火墙与跨章记忆滚存 |
| **Stage 3 审校返修** | `skills/peer-review-and-revision/SKILL.md` | 统一门禁验证、四遍整稿审与冷读包、导师批注改稿、审稿回复与跨章同步 |
| **Stage 4 合稿交付** | `skills/manuscript-delivery/SKILL.md` | 标题/摘要/结论终稿对齐、`rw.py cite` 冻结编号、LaTeX 与学校/期刊 `.docx` 模板交付 |
| **专项：文献综合** | `skills/literature-synthesis/SKILL.md` | 本地库优先、多源检索与三源核验、机制轴综合与反逐篇罗列 |
| **专项：去 AI 味** | `skills/academic-deai/SKILL.md` | 风险分级三档编辑、中英学术重构、字节级保护跨度校验与透明残留报告 |
| **专项：实验统计** | `skills/experiment-and-stats/SKILL.md` | `T1` 实验溯源、统计检验与效应量/95% CI 规范、真实与规划数据边界 |
| **专项：图表冷读** | `skills/figures-and-diagrams/SKILL.md` | 可复现 Python 数据图、矢量优先架构图（SVG/Mermaid/TikZ/Draw.io）与隔离冷读包 |

## 4. 统一无依赖 Python CLI（`scripts/rw.py`）

全平台（macOS / Linux / Windows / 沙箱）统一使用 `python3 scripts/rw.py`，三态报告只认 **`PASS` / `BLOCKED` / `DRAFT_ONLY`**：

- `python3 scripts/rw.py init <PROJECT>`：全量无截断扫描（自动折叠大散图目录）并初始化 `<PROJECT>/.paper/`
- `python3 scripts/rw.py audit-kb <PROJECT>`：全工作区高信号文件覆盖率与 `kb_roots` 审计
- `python3 scripts/rw.py digest <FILE>`：零依赖提取 `.docx` 段落/表格，多后端降级提取 `.pdf` 文本
- `python3 scripts/rw.py check <PROJECT> [--stage prepare|write|review|all] [--profile light|strict] [--submission]`：统一门禁总检并写入 `.paper/state.json`
- `python3 scripts/rw.py snapshot <FILE>` & `python3 scripts/rw.py diff <FILE>`：改前自动滚动留档（保留 5 份）与字节级保护跨度校验（底层 `scripts/protected_diff.py`）
- `python3 scripts/rw.py cite <FILE...> --refs <PROJECT>/.paper/refs.json --style gbt7714|ieee [--check]`：多章有序引文校验或按首次出现冻结编号
- `python3 scripts/rw.py status` / `verify-refs` / `coldread` / `test`：项目状态看板、文献三源验真、冷读包与仓库全量自检

## 5. 按需手艺分册与外部参考
- `references/craft/INDEX.md`：8 份按需加载写作手艺分册（引言机制轴、方法组件叙事、结果报数、中英 AI 词库、中文节奏、图表冷读、审稿回复）。
- `references/sources/INDEX.md`：Princeton ZLab 写作与图表指南、于静课程整理与署名许可（`references/sources/ATTRIBUTION.md`）。
