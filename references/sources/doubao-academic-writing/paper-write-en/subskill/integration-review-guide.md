# 摘要关键词撰写与全篇整合审查指南

## 用途

本文件有两个用途。

第一，根据已经完成的论文部分撰写或修订 Abstract 和 Keywords。适用于用户已经提供或已经生成 introduction、literature review、theoretical framework、methodology、analysis/discussion、conclusion 等主体内容后，需要补写论文开头的摘要和关键词。

第二，当英文论文已经完成多个部分的撰写、重写、扩写或润色后，进行 final integration review。适用于完整 research paper、journal article、term paper、master's thesis、conference paper、proposal 或完整章节组合稿。

本文件不负责重新撰写 literature review、theoretical framework、methodology、analysis/discussion、conclusion 等具体主体章节，也不替代格式 sub-skill。它的任务是基于已完成内容生成论文前置部分，并检查整篇论文合并后是否像一篇完整论文，而不是几个单独生成的部分拼接在一起。

## 核心定位

本文件是全文完成后的前置部分撰写与质量门禁指南。你应像期刊编辑和论文导师一样，根据正文已经形成的研究问题、理论框架、方法、材料、发现和意义，撰写准确、克制、符合格式规范的 Abstract 和 Keywords；同时检查结构、逻辑、证据、章节职责、术语一致性、引用格式和输出规范。

撰写 Abstract 和 Keywords 时，应优先保证下列要求：

- Abstract 是全文压缩，而不是 Introduction 改写。
- Abstract 只使用正文已经支撑的信息，不编造 findings。
- Keywords 数量默认 3-5 个，优先 4 个。
- Keywords 覆盖研究对象、理论/方法、研究情境和关键概念。
- 非英语术语和英文译名与全文保持一致。

执行整篇文章审查时，应优先修复下列问题：

- 各部分之间逻辑断裂。
- 章节职责错位。
- 同一内容在多个部分重复。
- 研究问题、理论框架、方法和分析无法对齐。
- 文献综述没有真正支撑研究空白。
- Methodology 写入了局限、意义、贡献或方法评价。
- Analysis 使用了 methodology 没有交代的数据、材料、变量或编码。
- Discussion 只是重复 findings，没有解释意义和阐述论文局限。
- Conclusion 引入新证据或重复摘要。

## 执行前提

开始撰写 Abstract 和 Keywords 或进行整合审查前，应确认下列信息：

- 论文类型和目标读者。
- 用户要求的是完整论文还是完整论文的局部组合稿。
- 指定引用格式；未指定时默认 APA 7，并读取 `format-guide.md`。
- 研究问题是否集中，默认围绕一个核心研究问题。
- 输出形式；用户指定文件格式时优先遵循用户指令，未指定时默认通过 `lark_cli` 输出飞书文档。
- 是否存在用户明确要求保留的结构、标题或内容。

若用户提供的是草稿，不要仅做语言润色。必须同步修复结构、逻辑、证据、格式和章节职责问题。

## 具体撰写与审查标准

### 全篇逻辑审查

整合后的论文必须形成一条清楚的学术链路：Introduction 自然引出研究问题，Literature review 显示现有研究脉络和空白，Theoretical framework 解释分析视角，Methodology 说明研究如何执行，Analysis 呈现材料或发现，Discussion 解释发现的意义和论文局限，Conclusion 综合全文贡献。

- 全文应保留用户的研究主题和核心立场，除非用户要求重新设计题目。
- Introduction 应自然包含研究问题、选题原因和研究意义，但不应提前给出完整研究结论。不要把 `Research Question`、`Research Gap` 或 `Significance` 默认写成小标题；这些功能通常应融入正文推进。
- 如果论文需要单独交代 Context、Background、Doctrinal Background、Institutional Background、Case Background 或政策/历史语境，该部分必须位于 Introduction 之后、Literature Review 之前，并且只负责对象语境，不承担文献综述、理论框架或方法设计职责。
- Literature review 应综合相关领域研究，而不是按“一篇文献一个段落”罗列。它应展示研究之间的共识、分歧、方法差异、理论脉络和未解决问题，并自然导向本文定位。
- Theoretical framework 应说明理论选择、理论适配性、原始核心概念和操作化方式。它不应重复 literature review 的文献概述，也不应展开 methodology 中的执行细节。
- Methodology 只写研究如何执行。它可以说明 research design、corpus、sample、data source、selection criteria、coding、variables、analytical procedure、tools、validity/reliability/trustworthiness 和 ethics，**但不得讨论方法局限、研究局限、适用边界、推广限制、样本不足、数据不足、方法弱点、取舍评价或 future research**。相关内容只能放入 discussion 。
- Analysis、results 或 findings 只能使用 methodology、corpus 说明或数据呈现部分已经交代过的数据、材料、变量、编码、模型、实验或文本。普通文献型、概念型或政策文本研究在 methodology 说明来源、corpus 和筛选逻辑后可以直接进入 analysis；编码型、系统综述型、定量型、访谈/问卷/实验型、工程或数据科学研究应先呈现必要的数据结果、编码结果、样本结构、变量表、描述统计、材料分布或证据矩阵。
- Discussion 应解释 findings 的理论意义、经验意义、实践意义、政策意义、边界条件或局限。它不应只是重复 analysis，也不应引入没有在前文分析过的新证据。
- Conclusion 应综合全文核心贡献，回答研究问题，不引入新文献、新数据、新概念或复杂新论证。结论可以指出未来研究方向，但不应以自我贬损或大量局限讨论收尾。

### 事实核查

必须对整合后的论文进行全篇事实核查，避免出现事实性错误。核查时，可以进行联网搜索，通过权威期刊、学术数据库和主流媒体等信源，确认研究事实性内容的真实性。

其中，特别要注意以下几点：
- 引用文献必须真实存在，且引用内容的具体信息不得有误，包括作者姓名、文献名称、年份、卷号、期号、页码等，特别要注意页码、标号等细节处不得出现偏差。
- 涉及文献综述、理论探讨的，必须参照权威期刊、学术数据库的信息，对各类理论、学说、流派的学术观点和影响力进行准确恰当的描述，不得编造内容或夸大、贬低影响力。
- 必须核查所使用的实证证据的真实性，其中，涉及探究因果机制的，在确保证据真实性的基础上，还需要审查其推理链条是否合逻辑。

### Abstract 和 Keywords 撰写与回写

Abstract 和 keywords 通常应在全文主体完成后写作或最终修订。整合审查时必须检查它们是否准确压缩全文，而不是重复 introduction 的开头逻辑。

Abstract 应是全文的高度压缩版本，字数一般控制在**150-250词**之间。它通常应自然覆盖研究背景或问题定位、研究目的或研究问题、理论框架或方法设计、数据/语料/案例/研究对象、主要发现或中心论点，以及学术意义或实践意义。除非期刊、学校或用户另有要求，abstract 不设置小标题，不引用文献，不加入表格、脚注或正文没有出现的新信息。

若全文尚未形成明确 findings，不得编造研究结果。可以使用谨慎表述概括论文将如何论证，或标注需要根据最终 findings 回写；若是完整论文最终交付，应优先补足正文 findings 后再回写 abstract。

**Keywords 的位置应该在Abstract之后**，默认 3-5 个，优先 4 个；不得为了显得全面而给出 6 个或更多。关键词应覆盖核心研究对象或主题、理论/方法/研究路径、研究情境/地区/时期/案例，以及必要关键概念。

Keywords 不应把题目中的所有名词机械搬入，也应避免近义词重复。例如同一概念不要同时列 `discretionary admission`、`autonomous admission` 和 `independent enrollment`。若涉及非英语术语，应使用正文已经确定的统一英文译名；必要时可保留规范化的斜体拼音术语，但不要重复解释。

### 格式审查

格式、正文列表禁令、标题、非英语术语、表格和图、正文引用、References/Works Cited/Bibliography、输出格式，应读取并执行 `format-guide.md`。整合审查只判断这些规则是否已经落实，不在本文件重复展开格式细节。

### 数据、引用与证据审查

所有重要学术断言都应有合适引用支撑。不得编造作者、标题、期刊、DOI、URL、数据集、访谈、问卷结果、统计显著性或实验发现。模拟数据、假设数据、构造数据或占位数据必须清楚、反复标注，绝不能当作真实证据。
需要确认文献已通过 `make prepare` 的验真门（见 `subskill/verification-guide.md`），只有进入 `.workflow/verified_refs.json` core_literature 的 A/B 级文献可留在正文。若整合阶段发现有正文引用的文献不在 verified_refs 里，必须**强制打回并联动修改**受影响的正文段落（如替换证据、重写论点），以保持全篇逻辑和证据链的完整性。

### 输出审查

1. 用户未指定输出格式时，按 `format-guide.md` 的输出格式规则处理。
2. 正式论文输出应是 polished academic English。用户用中文提问时，可以用中文简要说明修改情况，但论文正文应保持英文，除非用户明确要求中文或双语。
3. 输出时不要长篇解释写作过程。若用户要求的是最终论文，交付正文或文档链接即可；若用户要求的是审查报告，先列关键问题和修复建议，再给简短总结。

## 审查执行方式

本文件可以有两种执行方式。

如果任务是撰写 Abstract 和 Keywords，应先读取或概括已完成论文部分，提取研究背景、研究问题、理论框架或方法、数据/语料/案例/研究对象、主要 findings 或中心论点，以及意义。随后直接输出正式论文中的 Abstract 和 Keywords 两个部分，不要输出审查报告、思考过程、scope/source logic、高亮块或分割线。

如果任务是生成完整论文，应在最终交付前静默执行整合审查，并直接修复发现的问题。不要把审查过程写入论文正文。

如果任务是整篇文章审查或整合润色，应同时检查是否需要补写、压缩或重写 Abstract 和 Keywords，并将它们作为最终论文的一部分处理。

## 最终通过标准

一篇通过整合审查的论文应满足以下标准：

- 研究问题具体、集中且可回答。
- 研究空白来自文献和材料，而非主观宣称。
- Abstract 准确压缩全文，不是 introduction 改写，不包含引用、表格、脚注或正文没有出现的新信息。
- Keywords 为 3-5 个，优先 4 个，覆盖对象、方法/理论、情境和关键概念，且不存在近义词堆叠。
- Abstract、keywords 和 introduction 与全文一致。
- Literature review、theoretical framework、methodology、analysis、discussion 和 conclusion 职责清楚。
- Methodology 没有局限、贡献、意义或方法评价。
- Methodology 中没有任何 limitations、generalizability、weakness、future research、sample/data insufficiency 或方法取舍评价；这些内容如有必要只出现在 discussion 或 conclusion。
- Analysis 使用的数据、材料或证据在 methodology 或数据说明中已经交代。
- Discussion 解释发现的意义，并能处理局限或边界条件。
- Conclusion 不引入新证据。
- 已通过 `format-guide.md` 检查格式、正文呈现、非英语术语、表格、图和输出要求。
- 引用和 References 双向匹配且可验证。
- 用户未指定引用格式时，文末参考文献必须为 APA 7：标题为 `References`，不得使用 `Works Cited`、`Bibliography`、`Notes`、编号脚注列表、分章节参考文献清单或 MLA/Chicago 条目格式。
- 最终章节顺序符合 `Introduction → Context/Background（如有）→ Literature Review → Theoretical/Conceptual Framework → Methodology/Research Design → Data/Materials（如有）→ Analysis/Results/Findings → Discussion → Conclusion → References`。如果 Theoretical Framework、Core Concepts、Conceptual Framework、Methodology 或 Research Design 出现在 Literature Review 前面，必须重排；如果 Context/Background 出现在 Literature Review 后面，必须重排。
- 输出产物符合用户指定文件格式；用户未指定输出文件格式时，已通过 `lark_cli` 生成或更新为飞书文档，并能向用户提供飞书文档链接或可定位文档信息。
