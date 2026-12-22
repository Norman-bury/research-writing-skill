---
name: writing-chapters
description: Use when drafting or rewriting chapters and sections in a paper or thesis project - enforces targeted KB loading, craft-guide adherence, contamination firewall, and chapter-memory relay
allowed-tools: Read Write Edit Bash
---

# 逐章起草与跨章衔接（Writing Chapters）

负责 `project` 模式下的逐章正文起草与改写。核心目标：**紧扣本地知识库实证材料、对齐作者写作风格、保持跨章术语与数字一致、并严守排版与纯净正文底线。**

## 1. 写前最小上下文装载（按章精准加载）

开写第 $k$ 章前，只读取本章必需的上下文，避免无关材料稀释注意力：
1. `<PROJECT>/.paper/meta.json`（确认 `lang`、`genre`、`discipline`、`citation_style`、`gate_profile`）；
2. `<PROJECT>/.paper/core-facts.md`（冻结真值、锁定术语与禁引红线）；
3. `<PROJECT>/.paper/chapter-memory.md`（前 $1 \dots k-1$ 章已定缩写/符号、已报数字、已抛伏笔）；
4. `<PROJECT>/.paper/voice-profile.md`（吸收节奏与主语习惯，**严守事实隔离条款**）；
5. `<PROJECT>/.paper/kb-index.md` 指名的本章专属 `T1/T2` 原件与文献资料；
6. 对应轨道/体裁/学科包与本章专属手艺分册（见第 2 节）。

## 2. 按章节类型精准路由

| 章节类型 | 必读技能 / 手艺分册 | 核心写作要求 |
| :--- | :--- | :--- |
| **引言 / 研究现状 / Related Work** | `skills/literature-synthesis/SKILL.md` + `references/craft/intro-axes.md` | 按机制轴综合对比，反逐篇罗列与套话模板，清晰导出本文研究问题与思路 |
| **理论框架 / 规范分析 / 史料论证** | `disciplines/{law,hss-empirical,hss-humanities}.md` | 遵循学科原生论证结构，不强套理工 IMRaD |
| **数据与预处理 / 研究对象** | `core-facts.md` + `kb-index.md`（T1 原表） | 交代数据来源、样本构成、清洗规则与划分边界，避免数据泄露 |
| **方法 / 模型 / 实验设计** | `references/craft/methods-component.md` + `tracks/en/guides/methodology-guide.md`（EN） | 按输入到输出（input-to-output）顺序讲清形式化构造与设计动机，避免 W08 名字复述功能 |
| **实验 / 实证结果与讨论** | `skills/experiment-and-stats/SKILL.md` + `references/craft/results-numbers.md` | 严守 `T1` 真值、百分点差口径、效应量与显著性边界，不逐格念表格 |
| **系统实现 / 工程落地** | 本地实测与架构资料 | 聚焦业务需求、架构分层、核心交互与实测验证 |
| **摘要、结论与终稿收口** | `skills/manuscript-delivery/SKILL.md` | 正文全部定稿后再写/回写，绝不复制粘贴引言或塞入正文未出现的新数字 |

## 3. 正文写作纪律与硬底线

节奏与去 AI 味细则见 `skills/academic-deai/SKILL.md` 与 `references/craft/rhythm-zh.md`：
1. **避免跨章重复与堆砌**：每章聚焦自身职责（引言讲问题与方向、数据章讲实证与清洗、方法章讲构造、实验章讲验证），不反复科普同一原理，也不把长段论点压缩成枯燥罗列。
2. **中英排版与引用底线**：
   - 中文正文严禁在汉字与英文单词/缩写、阿拉伯数字间夹入半角空格（`cjkspace` 硬闸）；
   - 中文正文严禁夹杂半角逗号/分号/冒号（`half` 硬闸）；
   - 顺序编码制起草期统一用 `[@key]`（对应 `.paper/refs.json`），定稿再由 `python3 scripts/rw.py cite` 冻结编号；
   - **正文污染防火墙（Contamination Firewall）**：严禁把写作指令、过程提示或去 AI 味审计栏混入正文工作稿文件。

## 4. 逐章闭环（一章一班次）

1. **改前留档**：若修改已有章节，先运行 `python3 scripts/rw.py snapshot <file>` 自动保存历史快照（滚动保留 5 份）。
2. **正文起草与统一校验**：主代理写入纯净正文后，运行 `python3 scripts/rw.py check <PROJECT> --stage write` 一次性核验格式、正文污染、引文顺序与对应档位规则。
3. **按需精修与保护校验**：若需去 AI 味或学术润色，以 `project` 模式执行 `skills/academic-deai/SKILL.md`（仅回写纯净正文，审计写入 `.paper/deai-audit.md`），并运行 `python3 scripts/rw.py diff <file>` 确认数字、公式、引文与锁定术语零损伤。
4. **更新记忆并交付确认**：向 `.paper/chapter-memory.md` 追加本章 6–10 行记录，更新 `.paper/progress.md`，向用户汇报路径、字数与检查摘要，确认后再推进下一章。
