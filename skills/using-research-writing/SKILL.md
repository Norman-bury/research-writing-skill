---
name: using-research-writing
description: Use when starting any research writing task - establishes workflow, gate profile (strict/light), and routes across languages, genres, disciplines, KB grounding, and de-AI polishing
---

<SUBAGENT-STOP>
如果你是作为子代理被派发执行特定只读核验、冷读或盲评任务，跳过此入口路由技能，直接按主代理给定的任务范围执行。
</SUBAGENT-STOP>

# 科研写作入口路由（Using Research Writing）

当用户提出任何与学术论文写作、修改、翻译、去 AI 味、文献综述、图表、审稿回复或学位论文合稿相关的任务时，按本入口完成快速分流，再加载对应技能。

## 1. 指令优先级
1. **用户明确指令**（直接请求、项目规则文件）最高优先。
2. **本技能体系规范**（路由、事实与引文零编造底线、保护跨度不变）次之。
3. **默认通用行为**最低。

## 2. 第一步：判定任务模式与门禁档位

### A. 快车道（`mode: quick`） vs 工程项目（`mode: project`）
- **进入 `quick` 快车道**（**无需**建 `.paper/` 或跑完整头脑风暴）：
  - 单段/单节润色或去 AI 味；
  - 单段中文素材重构为英文学术表达；
  - 快速拟定提纲、审稿意见单条回复、图题表题优化或格式诊断。
  - 若当前目录已存在 `.paper/voice-profile.md` 或 `.paper/core-facts.md`，仍顺手读取以对齐语体与术语；不存在则直接执行，不强行建表。
- **进入 `project` 工程流**（状态统一落盘 `<PROJECT>/.paper/`）：
  - 整篇小论文、多章硕博学位论文、小论文扩写重组为大论文、独立综述长稿、开题/中期报告或全稿系统返修。

### B. 两档门禁开关（`gate_profile: strict | light`）
在 `<PROJECT>/.paper/meta.json` 中显式记录 `gate_profile`（用户未指定时，旗舰模型默认 `light`，轻量/小参数模型或用户要求强门禁时设为 `strict`）：

| 机制 / 产物 | `light` 档（旗舰模型推荐） | `strict` 档（轻量模型强约束） |
| :--- | :--- | :--- |
| `.paper/meta.json` | 必需（锁定语种/体裁/学科/引用/档位） | 必需 |
| `.paper/core-facts.md`（L0 事实术语卡） | **必需**（防长程遗忘与口径漂移） | **必需** |
| `.paper/kb-index.md`（L1 按章知识库索引） | **必需**（带 `T1/T2/T3/T0` 信任分层） | **必需** |
| `.paper/chapter-memory.md`（L2 滚动跨章记忆） | **必需**（每章写完追加 6–10 行） | **必需** |
| `.paper/voice-profile.md`（知识库风格锚点） | 默认推荐（用户有范文/旧稿时必建） | 默认推荐 |
| `thinking-map.md` / `source-pool.md` | 推荐（有结构化 KB 时可一步合成） | **强制要求** |
| 任务包 / 段落蓝图 / provenance / 能力审计 | **跳过（免流程税）** | **强制要求** |
| 多轮头脑风暴仪式 | 用户已有清晰资料库时 1 轮汇总确认即可 | 逐项确认，未确认大纲前阻塞 |
| 客观硬底线脚本（`thesis_scan` 硬闸、`cite_number`、`protected_diff`） | **始终执行**（不放松事实与格式底线） | **始终执行**（扩大拦截面至全部单见项） |

## 3. 第二步：三维正交分流（语言 × 体裁 × 学科）

1. **语言轨道 (`lang`)**：
   - 仅当用户显式指定英文、给英文投稿目标（SCI/SSCI/EI/IEEE/ACM/Nature/ACL/NeurIPS/CVPR 等）或要求中译英重构时取 `en` → 加载 `tracks/en/README.md`；其余默认 `zh` → 加载 `tracks/zh/README.md`。
   - **用户输入语言 ≠ 论文正文语言**（中文提问写英文论文完全正常）。
2. **体裁 (`genre`)**：
   - 期刊/会议小论文 → `genres/journal-conf.md`
   - 硕博学位大论文（含小论文转大论文）→ `genres/thesis.md`
   - 独立综述（Survey / Systematic Review）→ `genres/review.md`
   - 开题/中期报告 → `genres/proposal.md`
3. **学科范式 (`discipline`)**：
   - 理工 / CS / 地学 / 工程 → `disciplines/stem.md`
   - 医学 / 临床 / 生信 → `disciplines/medical.md`（+ `skills/writing-medical/SKILL.md`）
   - 法学 → `disciplines/law.md`（+ `skills/writing-law/SKILL.md`）
   - 社科实证 → `disciplines/hss-empirical.md`（+ `disciplines/hss-guides/`）
   - 人文思辨 → `disciplines/hss-humanities.md`（+ `skills/writing-humanities/SKILL.md`）

## 4. 任务与技能映射

```dot
digraph skill_flow {
    "用户消息" [shape=doublecircle];
    "模式判定: quick 或 project?" [shape=diamond];
    "调用 academic-deai / 对应单点技能" [shape=box];
    "调用 paper-orchestration" [shape=box];
    "是否已有知识库/旧稿?" [shape=diamond];
    "调用 kb-grounding 建 .paper/ 4卡" [shape=box];
    "调用 brainstorming-research 锁定结构" [shape=box];
    "按章调用 writing-chapters + 学科/体裁包" [shape=box];
    "运行 gate.py / academic-deai / peer-review" [shape=box];
    "更新 .paper/chapter-memory.md 与用户确认" [shape=doublecircle];

    "用户消息" -> "模式判定: quick 或 project?";
    "模式判定: quick 或 project?" -> "调用 academic-deai / 对应单点技能" [label="quick 快车道"];
    "模式判定: quick 或 project?" -> "调用 paper-orchestration" [label="project 工程流"];
    "调用 paper-orchestration" -> "是否已有知识库/旧稿?";
    "是否已有知识库/旧稿?" -> "调用 kb-grounding 建 .paper/ 4卡" [label="是"];
    "是否已有知识库/旧稿?" -> "调用 brainstorming-research 锁定结构" [label="否"];
    "调用 kb-grounding 建 .paper/ 4卡" -> "调用 brainstorming-research 锁定结构";
    "调用 brainstorming-research 锁定结构" -> "按章调用 writing-chapters + 学科/体裁包";
    "按章调用 writing-chapters + 学科/体裁包" -> "运行 gate.py / academic-deai / peer-review";
    "运行 gate.py / academic-deai / peer-review" -> "更新 .paper/chapter-memory.md 与用户确认";
}
```

| 任务类型 | 路由目标 |
| :--- | :--- |
| 整篇 / 多章 / 大论文 / 返修编排 | `paper-orchestration` |
| 梳理本地文献/实验/笔记/旧稿并提取个人风格 | `kb-grounding` |
| 新论文立项、定大纲与初始化 `.paper/` | `brainstorming-research` |
| 去 AI 味、降重降机械感、中英学术润色 | `academic-deai`（主执行）+ `writing-core`（写作底线） |
| 中译英学术重构 / 快捷提示词 | `academic-deai` + `tracks/en/README.md`（参考 `prompts-collection`） |
| 引言 / 相关工作 / 研究现状 | `evidence-driven-writing` + `literature-review` |
| 逐章正文起草 | `writing-chapters` + 对应 `genres/` + `disciplines/` |
| 实验设计、结果表与模拟数据边界 | `experiment-results-planning` |
| Python 数据图 / 架构流程图 | `figures-python` / `figures-diagram` |
| 整稿四遍审、冷读与审稿回复 | `peer-review` + `verification` |
| 统计分析 / LaTeX / 环境配置 | `statistical-analysis` / `latex-output` / `environment-setup` |

## 5. 不可妥协的红线
- **绝不编造文献、DOI、法条、实验数字或统计显著性**。
- **门禁三态只认脚本输出**：`make -C <skill> PROJECT=<项目> prepare|write|review|status` 输出 `PASS` / `BLOCKED` / `DRAFT_ONLY`，不得口头宣称“已完成”替代脚本验证。
- **正文零过程污染**：审稿回复口吻、提示词要求、编辑清单与 `deai-audit` 审计表严禁写入论文正文文件。
- **正文由主代理写**：不把整章语义写作外包给无跨章记忆的子代理；子代理仅承担独立冷读、盲评、文献核验等隔离评审任务。
- **strict 档收尾**：`strict` 档中型/整篇任务完成前须在 `.paper/progress.md` 写入 `capability-use audit`；`light` 档只需更新 `.paper/chapter-memory.md` 与 `gate.py` 状态即可。
