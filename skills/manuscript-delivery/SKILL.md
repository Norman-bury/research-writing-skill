---
name: manuscript-delivery
description: Use when completing final manuscript integration (Title, Abstract, Conclusion alignment), freezing citation numbering, or delivering publication-ready LaTeX and institutional DOCX manuscripts from verified chapter drafts
allowed-tools: Read Write Edit Bash
---

# 终稿整合、引文冻结与 LaTeX / DOCX 合稿交付（Manuscript Delivery）

本技能是 `project` 模式的第 4 阶段（终点收口）：在全部主体章节经检验通过后，完成**全稿首尾对齐、引文编号冻结以及 LaTeX 或学校/期刊 `.docx` 模板交付**。

> LaTeX 模板解析细节按需读取 `skills/manuscript-delivery/references/latex-template-parser.md`；英文排版规范见 `tracks/en/guides/format-guide.md`。

## 1. 全稿终稿整合关（Post-Body Integration Pass — 必在主体章节完成后执行）

摘要、标题与结论绝不在开篇写死后弃之不顾；主体章节定稿后，依托 `.paper/core-facts.md` 与 `.paper/chapter-memory.md` 执行一次系统收口：
1. **标题核准**：准确反映核心问题、核心方法/视角与研究对象边界，不夸大未验证范围；
2. **中英文摘要重写与对齐**：
   - 中文硕博大论文：800–1,500 字（背景痛点 → 核心方法 → 实证/系统验证 → 主要结论四层）+ 对应高质量学术英文 Abstract（绝非机翻直译）；
   - 中文期刊小论文：250–400 字；英文期刊/会议 Abstract：150–250 words；
   - 摘要**不放引文、图表号、公式推导或正文未出现的新数字**；
3. **首尾闭环核对**：
   - 核对第 1 章抛出的每个研究问题与贡献，在结论章是否逐一给出客观回应；
   - 结论章重提炼而非复制粘贴摘要或引言；
   - 确认全文图号、表号、公式号、缩写首现定义与符号表无一错位。

## 2. 引文编号冻结与终稿清洁门禁

1. **终稿提交态全检**（零占位符、零正文污染、零硬闸错误）：
   ```bash
   python3 scripts/rw.py check <PROJECT> --stage all --submission
   ```
2. **顺序编码制引文冻结**（`gbt7714_numeric` / `ieee_numeric`）：
   将全稿按章顺序合稿后运行：
   ```bash
   python3 scripts/rw.py cite merged_draft.md --refs <PROJECT>/.paper/refs.json --style gbt7714 --out final_numbered.md --bib final_refs.md
   ```
   核对所有 `[@key]` 已转化为严格按首次出现递增的 `[1]...[n]`，参考文献列表与正文 100% 一一对应，且无 `R3` 仅题录或未授权文献混入。
3. **作者-年份制 / 脚注制核对**：核查正文内所有 `(Author, Year)` 或脚注与文末参考文献表/脚注首引完全一致。

## 3. 交付路径 A：学校 / 期刊 `.docx` 官方模板合稿（中文学位论文 / 医学 / 法学 / 人文高频路径）

处理官方 `.docx` 模板时，严禁直接覆盖损坏模板 XML 样式或残留前人痕迹：
1. **模板净身检查（复制一份作基础文件，绝不改原模板）**：
   - 先检查封面/内封元数据（题目、中图分类号、UDC、作者、导师与职称、学院、日期）无遗漏或前人占位；
   - 确认模板内无残留前人正文、孤立书签、遗留批注或损坏的子集嵌入字体（`.odttf` 缺字风险）。
2. **结构化注入或转换**：
   - 优先保留模板原生段落样式（标题 1/2/3、正文、图题、表题、三线表、参考文献样式）；可使用 `pandoc merged.md --reference-doc=template.docx -o out.docx` 做初稿转换，或用 Python `python-docx` / OOXML 精确回填至干净基础模板；
   - 面向导师审阅返修时，优先保留清晰修订留痕或提供逐章变更摘要。
3. **Word 端最终人工复核清单（交付前必提示作者）**：
   - 全选更新域（目录域、图表交叉引用域、页码域）；
   - 核查奇偶页眉/页脚、分节符、三线表跨页续表头、中英文双语图题/表题以及图内字体清晰度。

## 4. 交付路径 B：LaTeX 模板生成与编译（理工 / SCI / 顶会高频路径）

1. **解析官方模板**：将期刊/学校 `.cls` / `.sty` / `.tex` 放入 `latex-templates/`（解析规则见 `skills/manuscript-delivery/references/latex-template-parser.md`），遵循模板宏包、标题层级、图表环境与参考文献引擎（`bibtex` / `biblatex`）。
2. **从 `.paper/refs.json` 同步 `.bib`**：确保所有 `\cite{}` / `\citep{}` / `\citet{}` 键与 `.bib` 完全对应，绝不混入未核实条目。
3. **实编译核验**：执行完整编译链（`xelatex/pdflatex → bibtex/biber → xelatex × 2`），确认 0 Undefined Reference、0 Undefined Citation、无 Overfull `\hbox` 严重越界，再目视抽检输出 PDF 排版。
