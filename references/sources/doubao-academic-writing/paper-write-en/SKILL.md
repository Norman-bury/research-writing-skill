---
name: paper-write-en
description: >-
  Draft, rewrite, expand, and structurally improve English academic paper prose and core paper sections.
  USE WHEN: The user asks for English academic paper writing or rewriting, such as an introduction, theoretical framework, methodology, analysis/findings, discussion, conclusion, abstract, or academic-English transformation of Chinese source material.
  ALSO USE WHEN: The user asks for adjacent paper-related tasks that are outside this skill's scope, including Chinese-language papers, paper idea brainstorming, grammar/proofreading-only checks, reference list creation, in-text citation handling, citation style formatting, standalone literature/reference verification, DOI checks, document formatting/layout, translation-only work, or non-academic writing, so the assistant can politely decline, route the out-of-scope part to another skill when available, and explain this skill's scope instead of answering without the skill.
compatibility: Requires access to bundled reference files.
---

# 学术英文论文写作 workflow

本 workflow 用 Makefile 驱动，不靠自觉记流程。你只做两件事：**写英文正文**、**按 make 的提示补文件**。阶段顺序、前置依赖、什么算完成，全部由 `make` 强制，不由你判断走到哪一步。

## IRON RULES（最高优先级，共 10 条）

1. **只认 make**：不自行判断阶段，不凭记忆推进。不确定就运行 `make`，它会告诉你现在唯一该做的事。
2. **内容写进文件**：英文正文写入 `.workflow/paper_draft.md`，不在对话里交付正文。文件存在且通过检查才算做完。
3. **文献先验真**：需要引用时，候选文献写入 `.workflow/candidates.json`，由 `make prepare` 调 verify_literature 真实性核验，只有 A/B 级、通过 title/author/doi 校验的文献才可进正文。不凭记忆写文献。
4. **不编造**：不编造文献、数据、DOI、访谈、问卷结果、统计显著性、实验发现。构造/模拟数据必须标注。
5. **文内引用 + References**：正文文献性判断必须挂文内引用（作者-年份或编号），文末必须有 References，按体例（默认 APA 7）。
6. **正文连贯论述**：英文正文不用有序/无序列表；类别、变量、步骤改用表格。
7. **正文干净**：正文不得残留验真中间字段（scout_handoff、code_trace、authority_signal 等）、占位符、AI 过程说明。
8. **不碰门禁**：不修改 `scripts/` 下检查脚本、不改阈值、不注释检查、不手改 `.workflow/` 检查报告让流程通过。检查失败就改正文。
9. **交付只报三态**：完成度以 `make status` 结论为准，只报 PASS / BLOCKED / DRAFT_ONLY，不自我总结“已完成”。
10. **不派子 Agent**：语义写作自己完成。

前 7 条脚本会强制拦截，第 8 到 10 条靠遵守。

## 怎么运行（唯一入口）

在 `paper-write-en` 目录下，任何时候运行：

```bash
make
```

`make` 默认等于 `make deliver`，沿依赖链自动检查：准备（含文献验真）→ 正文 → 交付飞书。**停在哪一步就按它打印的提示做那一步**，做完再运行一次 `make`。

单独运行某阶段：

```bash
make prepare   # 校验 meta.json + 候选文献验真
make write     # 校验英文正文（引用体例/章节顺序/词数）
make deliver   # 生成终稿、创建飞书、读回校验（默认目标）
make status    # 打印 PASS / BLOCKED / DRAFT_ONLY
```

无外网或只想跑结构校验：全程加 `OFFLINE=1`。用户明确不要飞书：加 `SKIP_LARK=1`。

## 三阶段与产物

状态即文件。没有 handoff.json，没有你手动维护的 state.json。

| 阶段 | make 目标 | 你要产出的文件 | 通过后脚本生成 |
|---|---|---|---|
| 准备 | `prepare` | `.workflow/meta.json`、（需引用时）`.workflow/candidates.json` | `prepare_check.json`、`verified_refs.json` |
| 写作 | `write` | `.workflow/paper_draft.md` | `draft_check.json` |
| 交付 | `deliver` | 无需手写，脚本从终稿建飞书 | `paper_final.md`、`lark_check.json` |

### 准备阶段

1. 判定并写 `.workflow/meta.json`，字段取值须落在枚举内：

```json
{
  "task_scope": "full_paper|section|revise|abstract",
  "paper_type": "research_article|term_paper|journal_article|conference_paper|thesis|proposal|other",
  "citation_style": "apa7|mla9|chicago18|bluebook",
  "needs_citation": "yes|no",
  "output_target": "lark|markdown_only|docx"
}
```

2. 需要引用时，把候选文献写入 `.workflow/candidates.json`（结构见 `scripts/references.sample.json`），每条至少含 title、first_author、url，尽量含 doi、container_title、year。`make prepare` 会调 verify_literature 联网核验真实性与质量凭据，只有 A/B 级进 `verified_refs.json` 的 core_literature。核验方法见 `subskill/verification-guide.md`。

### 写作阶段

按需读取 subskill 各 guide 写英文正文到 `.workflow/paper_draft.md`：

- 完整论文功能顺序：Title、Abstract、Keywords、Introduction、Literature Review、Theoretical/Conceptual Framework、Methodology、Analysis/Results/Findings、Discussion、Conclusion、References。
- 文献选择/综述：`subskill/literature-review-guide.md`
- 理论框架：`subskill/theoretical-framework-guide.md`
- 方法：`subskill/methodology-guide.md`
- 分析与讨论（含改写润色）：`subskill/analysis-discussion-guide.md`
- 结论：`subskill/conclusion-guide.md`
- 摘要、关键词与全篇整合审查、语言收尾：`subskill/integration-review-guide.md`
- 格式、标题、非英语术语、References、表格图：`subskill/format-guide.md`、`reference/*.md`

写作硬约束（脚本会查）：只用 verified_refs 里的文献；章节顺序符合功能序；正文连贯不用列表；默认 APA 7，不得用编号脚注/Id./Ibid.；不残留验真中间字段。

格式硬约束（脚本查不到，但必须遵守）：

- 凡涉及正文呈现、标题、非英语术语、引用格式、References、表格、图或输出文件格式，必须读取 `subskill/format-guide.md`。
- 表格和图必须读取并遵守 `reference/table-figure-guide.md`。**不得**用 lark-cli 的表格/图形功能或 Markdown 表格功能生成论文表格、图；`lark-cli` 只用于 deliver 阶段创建/交付飞书文档本身。
- References 条目按体例读对应指南：APA 7 读 `reference/apa7-format-guide.md`，MLA 9 读 `reference/mla9-format-guide.md`，Chicago 18 读 `reference/chicago18-format-guide.md`。

### 交付阶段

正文过 `make write` 后，`make deliver` 自动：生成终稿 → lark-cli 建飞书 → 设权限 → 读回 → check_lark 校验标题/引用/禁花哨块 → 打印链接与三态。飞书文档保持学术风格，禁 callout/彩色块/折叠块/emoji/装饰卡片。

## 三态交付口径

最终回答状态由 `make status` 给出，你只如实转述：

- **PASS**：正文检查通过且飞书已交付（或跳过飞书），附链接。若验真是离线/降级模式，status 会标注“文献真实性未联网核验”，据实转达。
- **BLOCKED**：卡在某阶段，说明卡点与 next 指令。
- **DRAFT_ONLY**：正文存在但检查未过或未交付，标注未验收草稿，禁止说“已完成”。

## 边界范围（不命中本 skill）

- 中文论文、中文论文完整写作、中文论文逐句翻译 → 走 `paper-write-zh`。
- 综述类 review article、standalone literature review paper。
- 仅选题/头脑风暴、仅语法校对/降重、独立参考文献制作/引用格式转换/排版美化。
- 非学术文案、营销文案、纯翻译、PPT、简历。

不命中时简短说明本 skill 只处理英文论文正文或核心章节的起草、改写、扩写与结构性优化，并请用户改提相应需求。将中文材料改写为英文论文时，按学术英文重构而非逐句翻译。

## 可用脚本（由 Makefile 调用，一般不手动跑）

- `scripts/check_prepare.py`：校验 meta，编排文献验真。
- `scripts/verify_literature.py`：真实性核验引擎（Crossref/OpenAlex/Semantic Scholar 三源，DOI 反查、标题相似度、引述核对、质量凭据）。
- `scripts/check_draft.py`：英文正文形态检查（词数、章节顺序、引用体例、验真痕迹、禁列表）。
- `scripts/check_lark.py`：飞书读回校验。
- `scripts/status.py`：三态结论。

脚本是强制门卫；论文的学术质量、论证对错仍由 subskill 方法论与人工审查负责。
