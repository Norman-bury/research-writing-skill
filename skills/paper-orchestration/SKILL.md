---
name: paper-orchestration
description: Use when a research-writing task is a project-level effort spanning multiple sections, full-paper drafting, multi-chapter thesis writing, journal-to-thesis restructuring, or full-manuscript revision
---

# 论文项目编排（Paper Orchestration）

本技能负责 `mode: project` 任务的阶段控制、知识库接力、门禁调度与审校闭环，防止“单次提示词裸写整篇论文导致前后口径打架、文献编造或跨章失忆”。

> 单段润色、去 AI 味、单段翻译重构、单条审稿意见回复等 `mode: quick` 任务不走本技能，直接走 `academic-deai` 或对应专项技能。

## 1. 两档门禁编排矩阵（读取 `<PROJECT>/.paper/meta.json` 中的 `gate_profile`）

| 编排环节 | `light` 档（旗舰模型：Claude / GPT / Gemini） | `strict` 档（轻量/小参数模型） |
| :--- | :--- | :--- |
| 项目状态目录 | `<PROJECT>/.paper/` | `<PROJECT>/.paper/` |
| 写前必备 4 卡 | `meta.json` + `core-facts.md` + `kb-index.md` + `chapter-memory.md`（推荐加 `voice-profile.md`） | 必备 4 卡 + `thinking-map.md` + `source-pool.md` |
| 大纲锁定 | 确认章节职责边界后写 `outline_confirmed: true` | 须另建 `.paper/chapter-architecture.md`（锁定文件名与 `min_chars`） |
| 任务包 & 段落蓝图 | **免填**（由主代理按章直连 4 卡写作） | **强制**：每章写前须在 `.paper/task-packets/` 与 `.paper/blueprints/` 落盘 |
| 写作门禁 | `gate.py write`（`--profile light`：仅硬拦客观事故） | `gate.py write`（`--profile strict`：拦截硬闸 + 单见型 AI 味） |
| 审校门禁 | 推荐跑 `academic-deai`（报告落盘 `.paper/deai-audit.md`）+ 关键图表冷读 | **强制**：`.paper/four-pass-report.md` + `.paper/coldread/manifest.json` + `.paper/progress.md` 写入 `Capability-use audit` |

## 2. 执笔所有权与子代理边界（零歧义规则）

- **正文语义写作由主代理完成，不委派子代理代写章节正文。** 原因：多章长程写作高度依赖对 `.paper/core-facts.md`、`.paper/chapter-memory.md`、`.paper/voice-profile.md` 与跨章逻辑张力的连贯把握；把章节切片外包给无完整上下文的子代理极易导致前后口径冲突与语体割裂。
- **子代理的正确用途**（独立隔离视角）：
  1. **文献检索与真实性初核**（输出候选池交 `scripts/verify_literature.py`）；
  2. **独立图表冷读**（仅读取 `scripts/coldread_packet.py` 产出的图+图题包，不看正文）；
  3. **独立四遍审 / 盲评审稿**（以审稿人视角检错，审者 ≠ 作者）。
- 无论是否使用子代理审校，**代理评审不能替代用户的最终签核**。

## 3. 阶段识别与推进流

| 阶段 | 触发条件 | 动作与目标技能 | 阶段门禁命令 |
| :--- | :--- | :--- | :--- |
| **S0 建卡立项** | 新项目、首次接入知识库、或大纲未锁定 | 有本地资料先跑 `kb-grounding`（`scripts/kb_init.py`）建 `.paper/` 4 卡；再经 `brainstorming-research` 确认 `meta.json` 与大纲 | `gate.py prepare --project <P>` |
| **S1 证据准备** | 引言 / 相关工作 / 综述缺可靠文献或证据链 | `evidence-driven-writing` + `literature-review` + `scripts/verify_literature.py` | 检查 `.paper/source-pool.md` |
| **S2 逐章起草** | 按章/按节撰写正文（一次只推进一章或一核心节） | 读取 4 卡 + 对应 `tracks/` + `genres/` + `disciplines/` → 调用 `writing-chapters`；写完立刻更新 `.paper/chapter-memory.md` | `gate.py write --project <P>` |
| **S3 图表与实验** | 需补实验协议、结果表或 Python/架构图 | `experiment-results-planning` + `figures-python` / `figures-diagram` | 严禁 mock 冒充实测 |
| **S4 审校与去 AI 味** | 章节或全稿初稿完成 | `academic-deai`（`project` 模式静默写回正文，报告追加 `.paper/deai-audit.md`）+ `peer-review` + `coldread_packet.py` | `gate.py review --project <P>` |
| **S5 定稿交付** | 全部目标章节经用户确认且门禁通过 | 按 `output_target`（`markdown` / `latex` / `docx`）整理交付件并跑 `gate.py status` | 仅汇报 `PASS` / `BLOCKED` / `DRAFT_ONLY` |

## 4. `strict` 档过程产物规范（`light` 档可跳过）

### 任务包（`.paper/task-packets/<chapter>.md`）
```markdown
## Task Packet
- Scope: <本章目标文件与范围>
- Files to read: .paper/core-facts.md, .paper/kb-index.md (指定 KB-ID), .paper/chapter-memory.md, .paper/voice-profile.md
- Files allowed to edit: <唯一目标正文文件>
- Required skills & packs: <writing-chapters + 对应 tracks/genres/disciplines>
- Evidence/data inputs: <对应 T1/T2 路径或 verified 文献 ID>
- Rejection checks: 无过程污染、无未核实数字、符合 min_chars 与引用体例
- Validation commands: python3 scripts/gate.py write --project <PROJECT>
```

### 能力使用审计（写入 `.paper/progress.md`）
```markdown
### Capability-use audit
- Gate profile: strict
- Required skills:
- Skills actually used:
- KB assets consumed (T1/T2):
- Artifacts produced:
- Verification commands & states (PASS/BLOCKED/DRAFT_ONLY):
- Remaining risks / human sign-off items:
```

## 5. 高频失败模式（编排级拦截）
- 未读 `.paper/core-facts.md` 和 `.paper/chapter-memory.md` 直接开写后章，造成缩写重定义、公式符号撞车或与前文数据口径打架。
- 忽视用户的 `genre` 与 `discipline`，把社科章节顺序套到理工论文，或把期刊 300 字摘要模板套到硕士大论文。
- 把用户指令、编辑备注、审稿回复口吻或 `deai-audit` 清单泄漏进正文工作稿。
- 跳过 `gate.py` 校验，凭主观感觉宣布“全稿完成”。
