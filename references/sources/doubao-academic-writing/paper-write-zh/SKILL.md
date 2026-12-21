---
name: paper-write-zh
description: 中文学术论文写作workflow。用于中文论文起草、续写、整篇初稿、章节写作、文献综述、研究现状、开题、课程论文、学位论文、国内期刊论文和飞书云文档交付；覆盖技术理工、医学、法学、人文社科实证、人文学科思辨和综述分支。带引用正文必须先完成来源核验并显式文内引用。默认Markdown源稿加飞书云文档交付。英文论文起草走同级paper-write-en；投稿前评审或挑硬伤走doubao-academic-evaluator。
---

# 中文论文写作 workflow

本 workflow 用 Makefile 驱动，不靠你自觉记流程。你只做两件事：**写正文内容**、**按 make 的提示补文件**。阶段顺序、前置依赖、什么算完成，全部由 `make` 强制，你不要自己判断走到哪一步。

## IRON RULES（最高优先级，共 10 条）

1. **只认 make**：不自行判断当前阶段，不凭记忆推进。每次不确定就运行 `make`，它会告诉你现在唯一该做的事。
2. **内容写进文件**：正文写入 `.workflow/paper_draft.md`，不在对话里交付正文。文件存在且通过检查才算做完。
3. **来源先行**：涉及文献、法条、案例、史料、政策、数据、实验、指南、访谈时，先把已核验来源写入 `.workflow/source_pool.md`，每条含题录与可访问 URL，不凭记忆写事实。
4. **文献性判断必须文内引用**：综述、研究现状、引言、相关工作、理论框架、法学规范论证，必须显式文内引用，不能只列参考文献。
5. **Final 不留缺口**：Final 模式正文不得残留待补、待核验、mock、模拟数据、PLANNING DATA。
6. **正文干净**：正文不得残留 `**` `__` 加粗、`_..._` 斜体、emoji、HTML 上下标、AI 提示词、过程说明、用户指令。
7. **学科分流**：技术、医学、法学、人文社科实证、人文学科思辨、综述按各自结构写，禁止把文科论文套成理工实验结构。
8. **不碰门禁**：不修改 `scripts/` 下任何检查脚本、不改阈值、不注释检查、不手动编造 `.workflow/` 下的检查报告让流程通过。检查失败就改正文，不是改检查。
9. **交付只报三态**：完成度以 `make status` 的结论为准，只报 `PASS` / `BLOCKED` / `DRAFT_ONLY`，不自我总结“已完成”。
10. **不派子 Agent**：语义写作由你自己完成，不委派 OrganizeAgent 代写正文。

前 7 条脚本会强制拦截，第 8 到 10 条靠你遵守。绕过检查不会让论文变好，只会把问题藏到用户眼前的交付物里。

## 怎么运行（唯一入口）

在 `paper-write-zh` 目录下，任何时候运行：

```bash
make
```

`make` 默认等于 `make deliver`，它会沿依赖链自动检查：准备是否就绪 → 正文是否合格 → 交付飞书。**停在哪一步，就按它打印的提示做那一步**，做完再运行一次 `make`。不要跳过它直接写下一阶段。

单独运行某阶段检查：

```bash
make prepare   # 校验 meta.json 与来源池
make write     # 校验正文形态（会先要求 prepare 通过）
make deliver   # 生成终稿、创建飞书、读回校验（默认目标）
make status    # 打印 PASS / BLOCKED / DRAFT_ONLY
```

用户明确不要飞书时，全程加 `SKIP_LARK=1`，例如 `make deliver SKIP_LARK=1`。

## 三阶段与产物

状态即文件。没有 handoff.json，没有你手动维护的 state.json。

| 阶段 | make 目标 | 你要产出的文件 | 通过后脚本生成 |
|---|---|---|---|
| 准备 | `prepare` | `.workflow/meta.json`、（需引用时）`.workflow/source_pool.md` | `prepare_check.json` |
| 写作 | `write` | `.workflow/paper_draft.md` | `draft_check.json` |
| 交付 | `deliver` | 无需手写，脚本从终稿建飞书 | `paper_final.md`、`lark_check.json` |

### 准备阶段要做什么

1. 判断并写 `.workflow/meta.json`，字段取值必须落在枚举内：

```json
{
  "mode": "draft|final",
  "task_scope": "full_paper|chapter|section|paragraph|polish|check",
  "paper_type": "journal|degree|course|conference|review|proposal|other",
  "discipline_branch": "technical|medical|law|hss_empirical|hss_humanities|review",
  "needs_citation": "yes|no",
  "output_target": "markdown_and_lark|markdown_only|docx|chat_only",
  "citation_style": "gbt7714_numeric|author_year|footnote|apa|chicago|mla|template"
}
```

- 模式：用户说写一篇、初稿、先出完整稿 → `draft`；说终稿、投稿前、可提交、最终版 → `final`，但缺材料时降级为 `draft` 或阻塞。
- 学科分支：technical 工程计算机等；medical 医学生物临床；law 法条案例裁判；hss_empirical 政治经济管理社会教育传播的实证研究；hss_humanities 文史哲艺术马理论的思辨研究；review 综述述评。
- `needs_citation` 为 `yes` 时，必须建来源池。

2. 需要引用时，把已核验来源写入 `.workflow/source_pool.md`，建议表格：

```markdown
| ID | 来源 | 类型 | 证据层级 | 可支持的事实 | 可写入正文的判断 | 适用位置 | 风险 | URL |
|---|---|---|---|---|---|---|---|---|
```

只拿到题名或元数据的文献只能支持元数据层判断，不能写具体研究结论。中文文献没有可核验页面证据、导出引用或用户回填来源时，不得进入正式参考文献。各学科来源范围：technical 核验基础方法/模型/指标/数据集原始文献与实验材料；medical 核验指南/共识/原始研究与伦理注册样本统计报告规范；law 法条案号判决结果必须有可核验来源；hss_empirical 核验核心文献与数据问卷访谈案例政策；hss_humanities 核验原典/译本/史料/档案版本页码；review 说明检索范围/数据库/检索词/筛选标准。

### 写作阶段要做什么

先在脑子里定结构再落笔，把正文写入 `.workflow/paper_draft.md`（单文件，含标题、摘要关键词若需要、正文各章节、表格、图占位、参考文献）。

学科结构：

- technical：题目、摘要、关键词、引言、相关工作、方法、实验与结果、讨论、结论、参考文献。方法章有数据流与本文决策，实验章有指标基线数据与结果边界。
- medical：按研究类型选 IMRaD 或对应报告规范（CONSORT/STROBE/PRISMA/STARD/CARE/ARRIVE），列出伦理注册样本统计。
- law：问题提出、现行规定及不足、解释路径或案例评析、域外比较、完善建议、结语。区分规范解释、案例评价、制度建议，建议须回到前文问题与证据。
- hss_empirical：问题提出、文献综述、理论框架与假设、数据来源、结果分析、讨论与结论。说明变量材料样本方法边界。
- hss_humanities：问题提出、核心概念与理论视角、文本史料分析、分论点递进、总体判断。必须有中心论点，不堆材料摘录。
- review：研究问题、检索与筛选、主题综述、比较分析、主要争议、研究不足、未来方向、参考文献。按主题与争议组织，不逐年罗列。

写作硬约束（脚本会查）：只用来源池已有事实，不新增作者、年份、题名、法条、案号、实验数值、史实、理论归因；文内引用默认 GB/T 7714 顺序编码 `[1]`，若体例冻结为作者-年份/脚注/APA 等须全篇一致；结构化内容用表格，表题表注不与下一节标题粘连；图只写正式占位 `图X待绘制：图题。内容要求：...`，不写“此处插图”。Draft 模式的 mock 数据表注须写 `PLANNING DATA - replace before submission`；Final 模式不留任何缺口。

### 交付阶段做什么

正文通过 `make write` 后，`make deliver` 自动完成：复制终稿 → `lark-cli` 创建飞书文档 → 设公开权限 → 读回 XML → `check_lark.py` 校验标题/引用/表格/禁用花哨块 → 打印链接与三态。飞书文档保持学术风格，禁止 callout 高亮、彩色块、折叠块、大量 emoji、装饰性卡片按钮分栏；允许标题、段落、表格、必要列表、公式块或可转 LaTeX 源、正式图占位。

若飞书权限或登录阻塞：终稿 `paper_final.md` 已在，如实说明待转飞书，不宣称最终完成。

## 三态交付口径

最终回答的完成状态由 `make status` 给出，你只如实转述：

- **PASS**：正文检查通过且飞书已交付（或用户跳过飞书），附文档链接。
- **BLOCKED**：卡在某阶段，说明卡点与 `next` 指令。
- **DRAFT_ONLY**：正文存在但检查未过或未交付，明确标注这是未验收草稿，禁止说“已完成”“已交付”。

## 可用脚本（由 Makefile 调用，你一般不用手动跑）

- `scripts/check_prepare.py`：校验 meta 字段与来源池条数、URL。
- `scripts/check_draft.py`：正文形态检查，按学科分支切规则，含字数区间。
- `scripts/check_lark.py`：飞书读回 XML 校验。
- `scripts/status.py`：只读物理产物，输出三态结论。

脚本是强制门卫，论文的学术质量、论证对错、来源真伪仍由 `references/` 方法论与人工审查负责，脚本不替代判断。

## 深入参考（references/只供选读，不承载门禁）

按当前卡点读取对应文件：正文语言和章节落笔看`references/writing-core/SKILL.md`、`references/writing-chapters/SKILL.md`、`references/evidence-driven-writing/SKILL.md`；学科范式看`references/stem/SKILL.md`或`references/hss/SKILL.md`，HSS任务再按需读取`references/hss/section-templates.md`、`references/hss/citation-policy-examples.md`、`references/hss/formatting-output.md`、`references/hss/journal-formats.md`、`references/hss/review-question-framing.md`、`references/hss/submission-checklist.md`；来源检索和综述合成看`references/literature-search/SKILL.md`与`references/literature-review/SKILL.md`。
