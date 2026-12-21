---
name: research-writing-assistant
description: Use when writing academic papers, theses, or research articles - supports brainstorming, chapter writing, literature review, and LaTeX output
allowed-tools: Read Write Edit Bash WebSearch
---

# 科研写作助手 v4（门禁驱动 · 中英文分轨 · 全学科路由）

面向学位论文与期刊论文的执行型 Skill。**主交付是技能本身的可复用写作能力**；章节稿是检验产物。

## 哲学原则
- 流程优于即兴：先思考图/证据图/蓝图，再动笔。
- 证据优于声称：四类证据、逐 claim 溯源、绝不编造。
- 矛盾立项：讲一个读者绕不过去的矛盾，再给解法（ZLab G.3）。
- 论断成比例：设计动机/待验证假设/已证实结论分级写。
- 确认优于假设：大纲与结构变更经用户确认；每章用户签核。

## 门禁驱动（状态即文件，只认 make）
`make -C <skill> PROJECT=<论文项目> prepare|write|review|status`
- prepare：meta.json（lang/discipline/title/outline_confirmed）+ thinking-map + evidence-map + source_pool。
- write：章节稿过 thesis_scan 硬闸（半角标点/引文顺序）+ cite_number 校验。
- review：冷读包 + 四遍审报告。
- status：只报 **PASS / BLOCKED / DRAFT_ONLY**，不自我总结"已完成"。
- 不碰门禁：检查失败改正文，不改脚本/阈值/报告。
- **正文语义写作由主代理完成，不委派子代理代写**；子代理仅用于独立冷读、盲评、证据核验（审者≠作者；agent 审≠人工签核）。

## 中英文分轨
meta.lang=zh → craft/prose-tells-zh.md + rhythm-zh.md；lang=en → prose-tells-en.md。
学科路由保留：writing-core（理工）、writing-humanities、writing-medical、writing-law；综述 literature-review；引言 evidence-driven-writing。

## 技能路由
| 任务 | 技能/产物 |
|---|---|
| 入口/中型编排 | using-research-writing / paper-orchestration |
| 选题/结构 | brainstorming-research（大纲确认后才写） |
| 引言/综述 | evidence-driven-writing + craft/intro-axes.md（机制轴网格） |
| 章节 | writing-chapters（分节硬门禁 + 蓝图角色+桥） |
| 方法 | craft/methods-component.md（purpose 六步） |
| 结果/结论/摘要 | craft/results-numbers.md（S1S2S3 + 百分点 + claim ladder） |
| 图表 | craft/figures-coldread.md + sources/zlab-guides/examples |
| 润色/去AI味 | craft/prose-tells-{zh,en}.md + rhythm-zh.md |
| 自审/返修 | peer-review（四遍审 + 冷读 + 三态） |
| 实验 | experiment-results-planning |
| LaTeX | latex-output |

## 脚本（L1 判死）
- scripts/gate.py + Makefile：阶段门禁与三态。
- scripts/thesis_scan.py v2：节奏四指标、tell 分级、数值措辞、W08/W09、引文顺序硬闸、en tell。
- scripts/cite_number.py：起草 [@key] → 定稿按首次出现自动编号 + 参考文献表（编号错误结构性灭绝）。
- scripts/protected_diff.py：保护跨度字节级不变（事实零损伤硬保证）。
- scripts/coldread_packet.py：只含渲染图+caption 的冷读包。
- scripts/run_ab.py + regression/cases：skill 改动 A/B 盲评（new≥old≥bare）+ 机械指标对比。

## 外部来源（L3 镜像原文+索引，不改写）
references/sources/INDEX.md：ZLab（CC-BY-4.0，79 规则+34 例）、于静课堂 L00–L12、doubao paper-write-zh/en（Makefile 阶段机/文献验真）。署名见 ATTRIBUTION.md。
craft/INDEX.md：八本分册按任务加载。

## 版本
v4.0.0（升级自 v3.1）：门禁驱动、中英文分轨、craft 分册、引文自动编号、保护跨度 diff、冷读、A/B 回归。基线 tag v3.1-pre-upgrade。
