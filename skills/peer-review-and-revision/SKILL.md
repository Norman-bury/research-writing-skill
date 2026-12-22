---
name: peer-review-and-revision
description: Use when running four-pass manuscript audits, generating cold-read figure packs, verifying completion gates, handling advisor redlines or journal reviewer rebuttals, and propagating revisions across chapters
allowed-tools: Read Write Edit Bash Grep
---

# 整稿审校、改稿返修与验证门禁（Peer Review & Revision）

本技能统一负责**阶段验证**、**整稿四遍审校与冷读包**，以及**导师批注改稿与审稿返修（Revision & Rebuttal）**。核心铁律：**工具与代理审校不能替代作者本人的最终学术签核；宣称完成前必须真实运行脚本验证。**

## 1. 完章脚本总检

每完成一章正文，集中运行一次统一校验：
```bash
python3 scripts/rw.py check <PROJECT> --stage write
```
一次性核验：正文污染防火墙、中英/中数零空格、半角标点、多章有序引文编号、`[@key]` 键完整性及对应门禁档位（`light` / `strict`）规则。

## 2. 整稿四遍审校与冷读包（全稿定稿前）

全稿各章齐备后，按四遍结构化审校（`strict` 档须落盘 `.paper/four-pass-report.md` 与冷读包；`light` 档按需执行）：
1. **第一遍（结构与闭环）**：核对摘要—引言—方法—实验—结论是否首尾呼应，检查各章逻辑衔接与术语一致性。
2. **第二遍（证据、数字与口径自洽）**：交叉核验全文所有数字、表格、图注、样本量与 `.paper/core-facts.md` 一致；核查百分点差 vs 相对百分比及显著性检验支撑。
3. **第三遍（图表独立冷读）**：运行 `python3 scripts/rw.py coldread --paper <PROJECT>` 生成仅含渲染图与图题的隔离冷读包，检验不看正文能否读懂每张图（详则见 `references/craft/figures-coldread.md`）。
4. **第四遍（语体、排版与提交清洁度）**：执行 `python3 scripts/rw.py check <PROJECT> --stage all --submission`，确认零占位符、零正文污染、零硬闸错误。

## 3. 迭代改稿与审稿返修工作流（Revision & Rebuttal）

处理**导师批注、期刊复审意见、小论文转大论文重构或压缩篇幅**时，按以下 4 步执行：
1. **改前自动留档快照**：对每个待修改章节运行 `python3 scripts/rw.py snapshot <file>`，确保随时可回滚并做 `rw.py diff` 保护跨度比对。
2. **区分问题类型再动手（详则见 `references/craft/reviewer-response.md`）**：
   - **事实/口径/方法修改**：先更新 `.paper/core-facts.md` 与 `.paper/kb-index.md` 冲突裁决表，再修改正文；
   - **纯语言/篇幅压缩修改**：按 `skills/academic-deai/SKILL.md` 执行，严守保护跨度零损伤；
   - **无法补做的实验或超范围要求**：客观收束论断强度、在对应位置补充适用边界与局限讨论，绝不编造数据或盲目答应做不到的承诺。
3. **跨章联动同步核查**：只要改动涉及核心数字、符号/术语、模型结构、样本范围或主要结论，同步检查并更新 `.paper/core-facts.md`、`lock-terms.txt`、`chapter-memory.md`、受影响章节图表与中英文摘要/结论。
4. **审稿意见逐条回复稿（Response Letter）**：采用 `原意见编号与要点 → 本轮核查结论 → 具体修改落点（章节/图表号）→ 修订前后对照摘录` 结构，绝不把答辩式反驳口吻泄漏进论文正文。

## 4. 完成前验证门禁（Verification Before Completion）

宣称任何阶段“已完成/已通过”前，必须真实执行对应命令并如实报告退出码与摘要：
- 项目全量验证：`python3 scripts/rw.py check <PROJECT> --stage all [--submission]`
- 状态看板核对：`python3 scripts/rw.py status <PROJECT>`（三态只认 `PASS` / `BLOCKED` / `DRAFT_ONLY`）
- 精修防损校验：`python3 scripts/rw.py diff <file>`（确认 `protected spans identical` 或已 `--allow` 授权变动）
- 技能仓库自检（仅维护技能时）：`python3 scripts/rw.py test`
