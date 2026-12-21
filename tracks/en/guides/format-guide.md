# 文章格式与正文呈现指南

## 用途

当英文论文需要确定或检查 APA 7、MLA 9、Chicago 18 格式，处理标题层级、正文呈现、表格、图、正文引用、References/Works Cited/Bibliography 或输出格式时，使用本文件。

本文件负责格式选择和正文呈现硬规则；具体引用条目、标题层级、表格和图的细节必须读取对应 reference 文件。

## 格式选择

用户未指定格式时，默认使用 APA 7，并读取 `../citations/apa7-format-guide.md`。

用户指定 MLA 9 时，读取 `../citations/mla9-format-guide.md`。

用户指定 Chicago 18 时，读取 `../citations/chicago18-format-guide.md`。

不得在同一篇论文中混用 APA 7、MLA 9 和 Chicago 18，除非用户明确要求比较不同格式。若用户、学校、期刊或课程说明给出格式要求，以用户提供的要求优先，再用对应 reference 文件补足细节。

## 正文列表禁令

论文正文输出禁止使用有序列表或无序列表作为正文表达方式。除非用户、学校、期刊或特定格式明确要求，正文中不得出现 `1.`、`2.`、`-`、`*`、`•` 等列表结构，也不得出现“编号 + 加粗关键词 + 冒号解释”的工作文档式写法，例如 `1. **Official policy documents:** ...`。

需要呈现类别、数据来源、文献类型、变量、编码维度、分析步骤或比较信息时，应改写为连贯自然段，或使用符合 APA 7、MLA 9 或 Chicago 18 的表格。References 条目、表格编号、图编号和正式标题编号不属于此禁令。

该规则适用于 abstract、introduction、literature review、theoretical framework、methodology、analysis/results/findings、discussion 和 conclusion 的正式正文。内部写作计划、审查清单或用户明确要求的说明性输出可以使用列表，但不得把列表保留在论文正文中。

## 标题和章节

默认不使用 `Chapter 1`、`Chapter 2` 等机械章节标题，除非用户、学校、期刊或模板明确要求。正式论文应使用自然学术标题，如 `Introduction`、`Literature Review`、`Theoretical Framework`、`Methodology`、`Analysis`、`Discussion`、`Conclusion` 和 `References`，或更贴合主题的实质性标题。

不要把内部功能默认写成小标题，例如 `Research Question`、`Research Gap`、`Limitations`、`Significance`。这些功能通常应自然融入正文推进。若目标格式、学校模板或用户明确要求单列，则可以保留，但标题和内容仍应符合指定格式。

## 非英语术语

英文论文中必须出现非英语术语时，专有名词或制度化术语应按英语学术写作习惯首字母大写，例如 *Gaokao*。其他非英语专有名词同理；普通描述性词汇除非学科惯例要求，不随意大写。

非英语术语只解释一次，避免重复释义。优先使用清楚的首次出现格式，例如 `the National College Entrance Examination (*Gaokao*)` 或 `*Gaokao* (China's National College Entrance Examination)`。不要写成 `the national college entrance examination, or *Gaokao* (national college entrance examination)` 这类重复结构。

若论文涉及英语之外的语言，必须为关键术语确定一个英文译名，并在标题、abstract、keywords、标题层级、正文、表格、图注和参考文献说明中保持一致。除非确有分析必要并已解释区别，不要在同一概念之间来回切换近义译法。

## 表格和图

必要时使用表格或图让信息更清晰。此规则适用于所有学科：人文社科可以用表格或图呈现理论框架、政策时间线、案例选择、编码表、证据矩阵或比较发现；理工科、数据科学、医学和定量研究可以用表格或图呈现数据集、变量、模型架构、实验设计、统计结果、评估指标、稳健性检验、工作流程或模拟结果。

所有表格和图必须符合所用引用格式（未指定时按 `.paper/meta.json` 中的 `citation_style` 执行）。需要图表排版细则时读取 `../citations/table-figure-guide.md`。

不要把表格或图放入正文后完全不讨论。

## 引用和参考文献

正文引用和文末条目必须双向匹配。正文出现的每个引用都应在 References、Works Cited 或 Bibliography 中有对应条目；文末每个条目都应被正文实际引用，除非用户明确要求列 selected bibliography。

引用与参考文献格式按 `.paper/meta.json` 中的 `citation_style` 执行：理工/工程/CS 期刊会议默认采用 `ieee_numeric`（见 `../citations/ieee-numeric-format-guide.md`）；社科实证默认采用 `apa7`（见 `../citations/apa7-format-guide.md`）；人文按需采用 `mla9` 或 `chicago18`。选定单一格式后，正文引用与文末参考文献列表必须严格统一，不得混用多种体例。

所有重要学术断言都应有合适引用支撑。不得编造作者、标题、期刊、DOI、URL、数据集、访谈、问卷结果、统计显著性或实验发现。无法核查的来源应删除、替换或标注需要人工确认。

## 输出格式

正式论文正文、完整章节、章节组合稿或最终整合稿需要输出文件时，按 `.paper/meta.json` 中的 `output_target` 或用户明确指定的格式输出本地文件（默认本地 Markdown 章节工作稿，按需导出 LaTeX 或 DOCX）。

论文中的表格和图必须遵守 `../citations/table-figure-guide.md` 与 `skills/figures-python/SKILL.md` / `skills/figures-diagram/SKILL.md` 规范。不得把审校日志、元说明或任务清单混入正式正文文件。
