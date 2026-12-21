---
name: peer-review
description: Use before submission or when reviewing, auditing, or revising papers - covers four-pass manuscript audit, isolated figure cold-read, bias detection, and rebuttal discipline
---

# 同行评审与四遍自审（Peer Review & Self-Audit）

本技能用于投稿前整稿自审、章节级质量体检、图表冷读与审稿意见逐条回复。

## 1. 四遍整稿审（Four-Pass Audit）

将完整审校拆为 4 个互不混淆的维度（`strict` 档须将报告落盘至 `<PROJECT>/.paper/four-pass-report.md`；`light` 档按需落盘或聚焦关键章节）：

1. **第一遍：论证与结构（Argument & Structure）**
   - 引言提出的矛盾与贡献承诺，是否在方法、实验/实证与结论中一一兑现？
   - 节间因果是否咬合？是否存在方法章塞入局限、结论章引入新数据或摘要出现正文无出处数字的越界问题？
   - **快读测试（Fast-Reader Check）**：只看标题 + 摘要 + 图表与图题（不读正文），能否讲出一个完整、可信的研究故事？若不能，先修结构与视觉，再谈语言润色。
2. **第二遍：证据、数据与范围（Evidence, Data & Scope）**
   - 所有数值与 `.paper/core-facts.md` 及 `T1` 原始表完全一致？百分点差与相对百分比是否区分？无统计检验处是否误写“显著”？
   - 偏倚检查：是否回避阴性结果/失效案例？观察性研究是否滑向因果断言？模拟/规划数据是否仍残留未替换？
   - 引用是否真实可追溯、与论点一一对应、无编造或错配？
3. **第三遍：学术表达与去 AI 味（Academic Register & De-AI）**
   - 配合 `skills/academic-deai/SKILL.md` 与 `scripts/thesis_scan.py` 执行分级去 AI 味与 `protected_diff.py` 事实零损伤复核；
   - **严禁仅凭文风臆断作者是否使用了 AI**，只就具体语言问题（空壳套话、机械衔接、节奏呆板、口语化、过强断言）给出可验证修正。
4. **第四遍：交付完整性（Delivery Integrity）**
   - 朗读抽检关键段落，确认无憋气长句与病句；
   - 核对图表编号、公式编号、交叉引用、参考文献体例与正文污染防火墙（零过程注释、零 `deai-audit` 残留）。

## 2. 隔离图表冷读（Cold-Read Protocol）

- 运行 `python3 scripts/coldread_packet.py <chapter.md> --out <PROJECT>/.paper/coldread [--figdir <DIR>]`，构建**仅含渲染图与图题**的隔离包（排除正文论证、写作简报与既往聊天记录）。
- 派发独立审校视角（审者 ≠ 作者）按 `references/craft/figures-coldread.md` 与 `references/sources/zlab-guides/figure-guide-*` 逐图给出四态判定：`PASS` / `FAIL` / `N/A` / `UNINSPECTED`。
- **代理冷读 ≠ 人工最终签核**，所有图表的科学准确性仍需作者终审确认。

## 3. 门禁三态与审稿回复纪律

- **三态汇报**：审校与交付阶段仅依据 `scripts/gate.py review` 与 `scripts/gate.py status` 输出报告 `PASS` / `BLOCKED` / `DRAFT_ONLY`。门禁通过后若再次修改正文，须重跑受影响检查。
- **审稿返修**：收到审稿人意见后，配合 `references/craft/reviewer-response.md` 逐条建立“审稿意见 → 实质修改定位 → 正文同步修订（正文/摘要/图表口径一致）→ 礼貌、克制、逐点举证的回复信”；严禁把回复信里的辩护腔写入论文正文。

## 4. 评审报告输出结构（模拟审稿人模式）

```markdown
## 总体评估
- **研究概述**：<1–2 句>
- **总体建议**：接受 / 小修 / 大修 / 拒稿
- **主要优点**：<2–3 点，紧扣机制与证据>
- **致命/主要问题（Major）**：<按影响录用程度排序，逐条附原文位置与具体可执行修改建议>
- **次要问题（Minor）**：<符号、图表清晰度、引用格式、语言细节>
```
