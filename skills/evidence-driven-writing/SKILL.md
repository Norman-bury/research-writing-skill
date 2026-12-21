---
name: evidence-driven-writing
description: Use when writing or revising Introduction, Related Work, background, literature synthesis, or any section where references and verified evidence must drive claims
---

# 证据驱动写作（Evidence-Driven Writing）

本技能将“文献池与知识库证据”转化为有因果推进的学术论证，适用于引言（Introduction）、相关工作（Related Work）、研究现状与独立综述。

## 1. 准备门槛（按 `gate_profile` 分档）

- **`light` 档**：写前须在 `<PROJECT>/.paper/source-pool.md`（或 `.paper/kb-index.md`）确认可核验来源与对应论点映射，绝不凭记忆编造引用。
- **`strict` 档**：写前须额外落盘 `.paper/blueprints/<section>-blueprint.md`（逐段写明 Role / Main claim / Evidence IDs / Transition / Forbidden content），通过准备门禁后再起草正文。

## 2. 证据四分级与表达校准

每条拟写入正文的论断按证据支撑强度归类（决定措辞与备注，不在正文贴标签）：
1. **已核实一手证据（Verified）**：已读取原文、官方数据表或经 `scripts/verify_literature.py` 核验的文献事实 → 直接客观陈述并挂引。
2. **作者转述/摘要级证据（Author-reported）**：仅读到题录或摘要 → 严格限定在摘要层级陈述，不外推未读到的实验参数或子结论，并在 `.paper/source-pool.md` 标记待读全文。
3. **机制推断（Interpretation）**：基于前人现象提出的解释或假设 → 使用克制限定语气（“可能源于……”“在……条件下表现为……”），不写成已证事实。
4. **缺失或冲突证据（Missing / Conflicting）**：两篇文献结论相左或关键出处缺失 → 写 `[REF_NEEDED: ...]` 或显式交待分歧条件，绝不擅自折中、挑边或编造文献。

## 3. 机制轴网格（反逐篇罗列核心方法）

综述和相关工作最常见的失败是“张三（2020）做了 A；李四（2021）做了 B”的读书笔记式流水账（会被 `thesis_scan.py` 的 `w09` 捕获）。起草前按以下步骤重构：
1. 从本文的核心贡献反推出 **2–4 条机制/理论/方法轴**（如：背景建模方式、特征提取尺度、识别假设、数据依赖条件）；
2. 将同类代表性文献按轴归组，横向比较它们在各轴上的真实做法、适用前提与失效边界；
3. **只陈述前人做了什么及其适用边界**；若要写“X 忽略了/未能处理 Y”，必须确认 X 原文确实如此，而非主观臆断；
4. **删引文压力测试（Citation-Removal Test）**：把段落里的 `[1]` / `[@key]` 临时删掉，剩下的文字仍应是一段逻辑严密的递进论证，而不是残缺的主谓句拼盘。

## 4. 引言与相关工作叙事链路

### 引言标准推进链
1. **问题情境与具体约束**：直接切入真实对象/科学难题，戒“随着科技飞速发展”类宏大空话；
2. **已有技术/理论路线谱系**：按机制轴归类代表性研究；
3. **瓶颈链条（Bottleneck Cascade）**：交代各路线解决了什么、在何种条件下暴露出什么共性局限；
4. **本文定位与核心切入点**：针对上述未解矛盾，引出本文方法/理论视角；
5. **贡献概述与结构收束**：自然交代 2–3 条具体可验证贡献（不以冗长章节目录替代缺口论证）。

### 相关工作段落骨架
每段围绕 1 条主题轴组织：`主题界定 → 2–4 篇代表性研究对比综合 → 共性适用边界 → 向下一轴或本文方案的逻辑过渡`。若某段可以无损拆成 Excel 表格的逐行摘要，说明它还不是合格的学术综述正文。

## 5. 引文编号与正文防火墙
- **稳定键起草**：采用顺序编码制（`gbt7714_numeric` / `ieee_numeric`）时，起草期统一用 `[@key]` 对应 `<PROJECT>/.paper/refs.json`，定稿用 `scripts/cite_number.py` 按首次出现顺序自动赋号并生成参考文献表；采用 `apa7` / `author_year` / `mla9` / `chicago18` / `footnote` 时严格按 `tracks/` 对应规范执行。
- **禁止无出处泛指**：避免“大量研究表明……”“众多学者指出……”后不挂具体引文。
- **正文污染防火墙**：不把“按机制轴组织”“此处需补充两篇文献”等过程提示混入正文；可用示例见 `skills/evidence-driven-writing/references/gpr-introduction-example.md`（仅借鉴论证结构，严禁套用其领域内容）。
