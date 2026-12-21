---
name: brainstorming-research
description: Use when starting a new paper/thesis project or restructuring an unclear outline - clarifies language, genre, discipline, research contradiction, and initializes <PROJECT>/.paper/
---

# 科研立项与结构规划（Brainstorming Research）

在启动整篇论文或学位论文（`mode: project`）前，帮用户快速锁定语言、体裁、学科、核心研究矛盾与章节结构，并初始化 `<PROJECT>/.paper/`。

> 单段润色、去 AI 味、单段中译英重构、单条审稿意见回复等 `mode: quick` 任务无需经过本技能。

## 1. 按场景自适应节奏（拒绝僵化 7 轮问表单）

| 场景 | 执行方式 |
| :--- | :--- |
| **A. 用户已提供现成知识库 / 旧稿 / 开题报告 / 模板目录**（常见于大论文或返修） | **先扫描后汇总**：先调用 `skills/kb-grounding/SKILL.md` 扫描工作区并起草 `.paper/` 4 卡雏形，直接提取出语言、体裁、学科、题目、核心矛盾与推荐章节目录，**一次性汇总请用户确认或微调**，避免明知故问地逐条盘问。 |
| **B. 零起点新选题（尚无资料或只有模糊想法）** | **自然对话收敛**：每次提出 1–2 个聚焦问题（优先给推荐方案让用户确认，而不是抛空白选择题），依次锁定：① 体裁与目标语言/引用体例；② 学科范式与核心研究矛盾；③ 已有数据/文献/方法基础；④ 输出格式（Markdown / LaTeX / DOCX）与推荐章节骨架。 |

## 2. 路由默认值推导（不问显而易见的问题）

- **语言 (`lang`)**：国内期刊 / 中文硕博学位论文 / 中文开题 → 默认 `zh`；SCI / SSCI / EI / 国际顶会 / 英文投稿 → 默认 `en`。
- **引用体例 (`citation_style`)**：
  - `zh + stem/medical` → `gbt7714_numeric`
  - `en + stem/medical` → `ieee_numeric`（若目标会议/期刊指定作者-年份则改 `author_year`）
  - `zh + hss_empirical` → `author_year`（或按模板 `gbt7714_numeric`）
  - `en + hss_empirical` → `apa7`
  - `zh + law/hss_humanities` → `footnote`
  - `en + hss_humanities` → `chicago18` 或 `mla9`
- **门禁档位 (`gate_profile`)**：旗舰模型默认 `light`；轻量/小参数模型或用户明确要求强约束时设为 `strict`。
- **章节骨架参考**：按体裁加载 `genres/{journal-conf,thesis,review,proposal}.md` 与 `skills/brainstorming-research/templates.md`，并结合学科包 `disciplines/{stem,medical,law,hss-empirical,hss-humanities}.md` 定制。

## 3. 确认门禁与 `.paper/` 初始化

在正式动笔写整篇正文前，向用户呈现简明立项摘要：
- 题目（可暂定）、`lang` / `genre` / `discipline` / `citation_style` / `gate_profile` / `output_target`
- 核心研究矛盾与 2–3 条拟验证贡献
- 推荐章节结构与每章职责

获得用户明确确认后：
1. 运行 `python3 scripts/kb_init.py <PROJECT>`（或基于 `templates/project-init/` 创建）初始化 `<PROJECT>/.paper/`；
2. 写入 `.paper/meta.json`（确认后置 `outline_confirmed: true`）、`.paper/core-facts.md`、`.paper/kb-index.md`、`.paper/chapter-memory.md`（及 `.paper/voice-profile.md` 若有范文）；`strict` 档同步落盘 `.paper/thinking-map.md` 与 `.paper/source-pool.md`；
3. 创建工作稿目录（如 `chapters/`，或在 `meta.json` 的 `draft_paths` 中指向已有工作稿目录）；
4. 询问用户从哪一章开始（或按推荐顺序直接转交 `writing-chapters`）。
