# 飞书文档交付说明（deliver 阶段）

本文件说明 `make deliver` 阶段如何交付飞书文档，以及特殊情况如何处理。它不负责
论文内容写作、引用格式、表格或图的生成；这些继续遵守 `SKILL.md`、
`subskill/format-guide.md` 和 `reference/table-figure-guide.md`。

## 交付由 make 自动完成，不要手动建文档

飞书文档由 `make deliver` 从通过检查的终稿 `.workflow/paper_final.md` **一次性
创建**，随后设权限、读回并由 `check_lark.py` 校验。你**不要**在写作阶段手动
`lark-cli docs +create` 建占位、也不要边写边 `append`——那会绕过 make 的门禁。
写作阶段只把正文写进 `.workflow/paper_draft.md`，交付一步交给 `make deliver`。

deliver 内部执行（见 Makefile，无需你手动敲）：

```bash
lark-cli docs +create --title "<TITLE>" --doc-format markdown --content @paper_final.md --json
lark-cli drive permission.public patch --token <doc_id> --type docx --data '{"external_access": true, "link_share_entity": "anyone_readable"}' --yes
lark-cli docs +fetch --api-version v2 --doc "<url>" --doc-format xml
```

## 交付原则

1. 正式文件化交付至少产出 1 份飞书文档，链接由 deliver 打印。
2. 单篇完整论文、单个章节、章节组合稿或同一篇论文的修改稿，只交付 1 份文档，不按章节拆多份。
3. 用户明确指定 Word、PDF、Markdown、纯文本等非飞书格式时，用 `SKIP_LARK=1` 跳过飞书，按用户格式交付。
4. 环境无法调用 `lark-cli` 或拿不到 `document.url`/`document_id` 时，deliver 会失败；如实告知用户卡点，不得声称已完成飞书交付。

## 表格与图（硬约束）

论文表格和图必须按 `reference/table-figure-guide.md` 生成后再嵌入终稿；**不得**使用
飞书/Lark 表格功能、Markdown 表格功能或 `lark-cli` 表格/图形功能生成论文表格和图。
`lark-cli` 只用于创建/交付飞书文档本身。

## 读回校验查什么

`check_lark.py` 读回 XML 后校验：有标题、有 References、有文内引用（作者-年份或
编号）、无 callout 等花哨块、无占位符、无验真中间痕迹。任一不过，deliver 判 fail，
按提示修终稿后重跑 `make deliver`。

## 多文档特殊情况

仅当用户提出多个独立任务或多个独立产物（如“一份调研报告 + 一篇论文”、两篇论文、
明确要求不同版本/不同文件）才创建多份文档。这类超出单篇 make 流程的需求，需在
deliver 之外按用户要求分别处理，并在最终回复逐项列出各文档链接。
