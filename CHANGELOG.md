# Changelog

所有重要更改都将记录在此文件中。

格式基于 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)。

## [5.1.0] - 2026-12-22

### 新增与升级
- **知识库扫描、审计与解析能力全面升级**：
  - 修复 `kb_init.py` 原先 `limit=120` 字母截断缺陷，改为全工作区无截断扫描，并自动将超过 15 个同类散装图/数据文件的目录折叠为紧凑目录条目；
  - 新增 `python3 scripts/rw.py audit-kb <PROJECT>`，支持实时核查全库高信号文件覆盖率（`coverage_pct`）、漏登文件与 `meta.json` 中缺失的 `kb_roots`；
  - 新增 `python3 scripts/rw.py digest <FILE>`，纯标准库零依赖解析 `.docx`（含段落与表格），并支持 `pymupdf` / `pypdf` / `pdfplumber` / `pdftotext` / macOS `PDFKit` 多后端降级提取 `.pdf` 文本。
- **统一纯标准库 Python CLI（`scripts/rw.py`）**：
  - 统一入口（`init` / `audit-kb` / `digest` / `check` / `cite` / `snapshot` / `diff` / `status` / `verify-refs` / `coldread` / `test`）替代 `Makefile` 与 `.sh`/`.ps1` 遗留包装脚本，跨 macOS / Linux / Windows / 沙箱零依赖运行；
  - 新增改前自动滚动留档快照（`snapshot`，自动保留最近 5 份于 `.paper/snapshots/`）与 `diff` 自动比对最近快照，并将阶段状态统一落盘为 `.paper/state.json`（保留 `scripts/gate.py` 兼容层）。
- **21 → 10 模块结构瘦身与旧债清理**：
  - 将原先 21 个存在两代规则重叠的技能收口为 10 个边界清晰的生命周期与专项模块（`using-research-writing`、`kb-grounding`、`research-planning`、`writing-chapters`、`literature-synthesis`、`academic-deai`、`experiment-and-stats`、`figures-and-diagrams`、`peer-review-and-revision`、`manuscript-delivery`）；
  - 清理旧版残留的单一领域硬编码与环境强约束（如固定 conda 环境名、固定 SPSS 版本），统一五大学科规范至 `disciplines/`，并补齐 `.docx` 模板交付与迭代改稿/审稿返修流程。
- **跨平台条件 Hook（零噪音）**：
  - 重写 `hooks/run-hook.cmd` 为 macOS / Linux / Windows 三端 polyglot 脚本，调用 `hooks/rw_hook.py`；
  - 无 `.paper/meta.json` 的普通目录静默退出 `0`（零上下文污染）；检测到论文项目时在 `SessionStart`（含 `startup|clear|compact`）注入紧凑交接卡，并在 Claude Code `PostToolUse` 对受跟踪章节 `.md` 做极速灾难性格式快检。

### 修复
- 修复 `thesis_scan.py` 多项边界误报：自动屏蔽 Markdown 表格、引用块、`关键词：` 行与较长多子图中文/英文图注；支持多章有序流 `citeorder` 校验（第 2 章起编号不再误报从 `[1]` 重置）；中文子句气口按英文词加权，避免英文模型名/人名触发憋气误报。
- 修复 `cite_number.py` 多章联合校验（`--check` 接收多文件）与混合字符串/对象格式 `refs.json` 兼容问题。

## [5.0.0] - 2026-12-21

### 新增
- **三维正交路由与体裁/学科收口**：解耦任务模式（`quick` / `project`）、语言轨道（`zh` / `en`）、四类体裁（`genres/{journal-conf,thesis,review,proposal}.md`）与五大学科范式（`disciplines/{stem,medical,law,hss-empirical,hss-humanities}.md`）。
- **英文轨道补齐与人文社科指南并入**：建立 `tracks/zh/` 与 `tracks/en/`（含 8 份分节写作指南、APA 7 / MLA 9 / Chicago 18 及新增 `ieee-numeric-format-guide.md` 覆盖 IEEE/Springer/Nature/ACM 顺序数字引文）；并入 `disciplines/hss-guides/` 6 份中文社科/人文指南，彻底解耦第三方平台依赖。
- **两档门禁开关（`strict` / `light`）**：面向旗舰模型提供 `light` 档（保留 `.paper/` 四张防遗忘/风格卡与客观硬底线脚本，免除过程填表税），面向轻量模型保留 `strict` 档完整准备/任务包/蓝图/审校/能力审计强门禁。
- **知识库接地与防遗忘技能（`skills/kb-grounding/SKILL.md`）**：统一项目状态至 `<PROJECT>/.paper/`，定义四桶资产盘点、`T1/T2/T3/T0` 信任分层、多版本冲突裁决、L0–L2 三层防遗忘卡（`core-facts.md` / `kb-index.md` / `chapter-memory.md`）以及从用户知识库提取写作风格锚点（`voice-profile.md` + 事实隔离条款）；配套 `scripts/kb_init.py` 一键扫描初始化。
- **融合去 AI 味技能（`skills/academic-deai/SKILL.md`）**：融合中英双轨风险分级、三档编辑（`不改` / `仅微调` / `安全重写` + 混合风险段外层重写/内嵌锁定）、三档论断控制（含百分点歧义与无检验“显著”分轨处置）、中文禁用中英/中数盘古空格硬闸（`cjkspace`）、`voice-profile` 语体校准与三栏互斥透明残留报告；同时支持 `quick` 单段快车道与 `project` 正文零污染写回（审计追加 `.paper/deai-audit.md`）。
- **自动化验证体系**：新增 `scripts/verify_literature.py`（支持 `--offline` 结构校验降级）与 `tests/test_scripts.py`（34 项纯标准库单元测试）；`scripts/check_integrity.py` 新增零个人数据泄露、零正文版本冗余、零第三方耦合与零断链四重断言。

### 变更与清理
- 删除旧版冗余 `modules/`（14 个文件）、双轨 `plan-template/` 与全局个人论文硬编码数据（`references/refs.json`、`references/lock-terms.txt` 迁为 `templates/project-init/` 通用样例模板）。
- 清除所有活跃技能、手艺分册与入口文档中的历史版本补丁噪音，修复 `paper-orchestration` / `writing-chapters` / `writing-law` / `writing-humanities` 内部规则冲突。
- 重构 `scripts/gate.py`、`Makefile`、`scripts/cite_number.py`、`scripts/protected_diff.py`、`scripts/coldread_packet.py`、`scripts/run_ab.py`，统一读写 `<PROJECT>/.paper/`，移除硬编码目录与 P5 写死阻塞。
- 替换 `regression/cases/` 为 5 份通用跨学科中英文回归用例（理工综述、理工高风险公式、中文社科实证、英文 IEEE+LaTeX、英文 APA 7）。

### 修复
- 修复 `thesis_scan.py` 多项缺陷：屏蔽公式/代码后再检 `citeorder`（解决 `$r=[4,4,2,2]$` 误报硬闸）、收紧图表题跳过规则（不再漏扫 `表6展示了…`/`Figure 3 shows…` 正文段）、补全 `w08` 名字复述检测、修复行内 LaTeX `$p<0.01$` 与医学大写 `P=0.016` 误报、修复复合段末拔高漏报、修复连续引文键拉长中文气口误报，并新增 `--citation-style` 与 `--profile`。
- 修复 `protected_diff.py` 单字母英文单位缺少词边界导致 `3200 samples` 误匹配为 `3200 s` 的问题，并扩展支持 LaTeX `\cite*`/`\ref`/`\%`、统计记号与括号作者-年份引文。
- 修复 `gate.py` 提交模式漏拦 `[待补...]` 占位符以及 `strict` 档 `Capability-use audit` 模板占位预满足的问题。

### 验证
- L1 `scripts/check_integrity.py` 通过（0 泄露、0 版本冗余、0 断链）；
- L2 `tests/test_scripts.py` 34/34 全部通过；
- L3 10 个中英跨学科真实场景（含真实硕士大论文资料库 E2E 实战与 `strict` 阻塞→修复→通过闭环）全部通过；
- L4 5 组跨学科中英独立盲评 5/5 全胜（均分 11.3 → 23.9 / 25，`protected_diff` 全 0 损伤）；
- L5 Claude / Cursor 插件配置与 `hooks/session-start` JSON 注入校验通过。

## [4.1.0] - 2026-12-21

### 变更
- 收尾一致性：plugin.json×2 / README / README_EN 版本同步 4.1.0；paper-orchestration 与 writing-chapters 统一"主代理写正文、子代理仅独立审/核验"；using-research-writing 增加 make 门禁与三态路由；modules/writing-core.md 标记遗留兼容层；plan-template/progress 增加三态/冷读/独立审者字段。
- 新增 `scripts/check_integrity.py` 跨平台完整性自检（macOS 无 pwsh 亦可跑）；AGENTS 改用其为首选。

### 验证
- check_integrity.py 通过；gate prepare PASS / write 对未重编号旧稿 BLOCKED（预期）/ status 三态；A/B 三案例语义 new≥old；探针 §1.1 硬闸与 tell 全清。

## [4.0.0] - 2026-12-21

### 新增
- 门禁驱动：`Makefile` + `scripts/gate.py`（prepare/write/review/status，三态 PASS/BLOCKED/DRAFT_ONLY，状态即文件，不碰门禁）。借鉴 doubao paper-write-zh/en 阶段机。
- 中英文分轨：`references/craft/prose-tells-zh.md` / `prose-tells-en.md`（后者含 Kobak et al. 2025 实证频率比 + 聚簇规则）。
- craft 分册（L3 按需）：intro-axes（机制轴网格/tension 开头/grounding/去引用仍成论证）、methods-component（purpose 六步）、results-numbers（S1S2S3/百分点/claim ladder）、rhythm-zh（四字面指标+机器粗筛人念终审）、figures-coldread（ZLab FG + Visual Goldfish）、reviewer-response（四遍审/三态/fail-closed 回写）。
- 外部来源镜像原文+索引：`references/sources/`（ZLab CC-BY-4.0 79 规则+34 例、于静 L00–L12、doubao zh/en），署名 ATTRIBUTION.md。
- 脚本：`cite_number.py`（[@key]→首次出现 GB/T 顺序编号+参考文献表）、`protected_diff.py`（保护跨度字节级不变）、`coldread_packet.py`（只含渲染图+caption）、`run_ab.py`+`regression/cases`（skill 改动 A/B 盲评+机械对比）。
- `thesis_scan.py` v2：节奏四指标、tell 严重度分级、数值措辞、W08/W09、引文顺序硬闸（含区间展开）、en tell。
- plan-template：thinking-map / source_pool / meta.json（lang/discipline/outline_confirmed）。

### 变更
- 写作所有权：正文主代理写，不委派子代理代写；子代理仅独立冷读/盲评/证据核验（审者≠作者，agent 审≠人工签核）。
- 分节硬门禁：Intro/RW 无 verified 引用阻塞；Method/Results 可带 tracked debt；结构欠账≠语言欠账。
- 保留全学科路由（writing-humanities/medical/law）与 modules 兼容。
- 论断分级：已证实/设计动机/待验证假设三档；物理机制按"设计动机+待验证假设"写。

### 来源
ZLab G.1–G.5/FG（CC-BY-4.0）、于静课程、research2paper（DR_CAN）、academic-paper-writer 门禁、WenyuChiou 四遍审/回写、1235357 EGM 冷读、humanizer 分级、stop-slop 实证、Knowledge_Base rhythm、doubao 阶段机。

## [3.1.0] - 2026-05-10

### 新增

- 添加 `paper-orchestration`，用于中型/整篇论文任务的任务包、两阶段 review 和 capability-use audit。
- 添加 `evidence-driven-writing`，强制引言、相关工作和背景段落先形成 evidence map 与段落蓝图。
- 添加 `experiment-results-planning`，区分真实结果与 mock planning data，并要求实验协议、表格 schema 和图表 data manifest。
- 添加 `scripts/check_skill_integrity.ps1` 和 `scripts/research_quality_gate.ps1`，用于 skill 完整性和稿件质量门验证。
- README 增加 Python 本地图表、Gemini 提示词图示和科研写作讨论群入口。

### 变更

- 更新 `writing-chapters`、`literature-review`、`figures-python`、`verification` 和入口路由，使文献、方法、实验、图表和验证形成闭环。
- 更新 plan 模板，加入 task-packets、chapter-blueprints、review、evidence-map、table-schema 和 data-manifest 约定。
- 修复 `style_check.ps1` 的 UTF-8 读取问题，并增加正文污染检测。
- README 补充去 AI 化写作边界和 Pandoc 转 Word 的可选说明。

## [3.0.0] - 2026-03-19

### 新增

#### 多平台适配
- 添加 `.claude-plugin/plugin.json` - Claude Code 插件配置
- 添加 `.cursor-plugin/plugin.json` - Cursor 插件配置
- 添加 `.codex/INSTALL.md` - Codex 安装指南
- 添加 `.opencode/INSTALL.md` - OpenCode 安装指南
- 添加 `GEMINI.md` - Gemini CLI 配置
- 添加 `AGENTS.md` - 通用代理配置

#### Hooks 机制
- 添加 `hooks/session-start` - 会话启动脚本
- 添加 `hooks/hooks.json` - Claude Code hooks 配置
- 添加 `hooks/hooks-cursor.json` - Cursor hooks 配置
- 添加 `hooks/run-hook.cmd` - Windows 兼容脚本

#### 核心技能（新架构）
- `skills/using-research-writing/SKILL.md` - 入口技能，定义规则和路由
- `skills/brainstorming-research/SKILL.md` - 科研头脑风暴，多轮问答确认论文信息
- `skills/writing-chapters/SKILL.md` - 章节写作，逐章输出
- `skills/latex-output/SKILL.md` - LaTeX 模板支持

#### LaTeX 功能
- 添加 `latex-templates/` 目录 - 用户放置学校/期刊模板
- 添加 `latex-templates/README.md` - 模板使用说明
- 支持解析用户模板结构并生成对应 .tex 文件

#### AI 约束强化
- 使用 `<EXTREMELY-IMPORTANT>` 标签强调关键规则
- 使用 `<HARD-GATE>` 标签设置强制门禁
- 添加 Red Flags 表格防止 AI 跳过流程
- 每个技能添加 Checklist 追踪

### 变更

#### 架构重构
- 将 `modules/` 下的模块重构为 `skills/` 格式
- 每个技能独立目录，包含 `SKILL.md`
- 添加 YAML frontmatter（name, description）

#### 头脑风暴流程
- 新增 7 轮问答流程：
  1. 论文类型确认
  2. 学科领域确认
  3. 论文题目确认
  4. 研究背景与目的
  5. 研究方法/技术路线
  6. 章节结构确认
  7. 汇总确认

#### 输出结构
- 章节输出到 `chapters/` 目录
- 每章一个独立 .md 或 .tex 文件
- 文件名使用英文避免路径问题

### 技能列表（共 15 个）

| 技能名称 | 描述 |
|----------|------|
| using-research-writing | 入口技能 |
| brainstorming-research | 头脑风暴 |
| writing-chapters | 章节写作 |
| latex-output | LaTeX 输出 |
| literature-review | 文献综述 |
| figures-python | Python 图表 |
| figures-diagram | 流程图/结构图 |
| peer-review | 自审检查 |
| statistical-analysis | 统计分析 |
| environment-setup | 环境配置 |
| prompts-collection | 提示词集 |
| writing-core | 核心写作规范 |
| writing-humanities | 文科写作 |
| writing-medical | 医学写作 |
| writing-law | 法学写作 |

## [2.5.0] - 2026-03-04

### 变更
- 更新版本号和日期
- 修复模板通用性问题

## [2.0.0] - 2026-02-26

### 新增
- 初始版本
- 基础模块：writing-core, literature-review, figures-python 等
- plan-template 目录结构
- scripts 目录（init_plan, style_check）
