---
name: writing-chapters
description: Use when drafting or expanding manuscript chapters in a paper or thesis project - grounds writing in .paper/ memory cards, discipline/genre playbooks, and writes one chapter at a time with user confirmation
---

# 章节写作（Writing Chapters）

负责 `project` 模式下各章节的逐章起草与改写。核心目标是**基于项目知识库写出结构紧扣、事实准确、风格贴近作者范文、且无机械 AI 腔的论文正文**。

## 1. 写前门禁与上下文装载

开写任何章节前，按当前门禁档位完成以下装载：

1. **全档位必读（`light` & `strict`）**：
   - `<PROJECT>/.paper/meta.json`：确认 `lang`、`genre`、`discipline`、`citation_style`、`gate_profile`、`outline_confirmed`。
   - `<PROJECT>/.paper/core-facts.md`：核对核心矛盾、冻结单源真值、锁定术语与符号、禁引红线。
   - `<PROJECT>/.paper/kb-index.md`：定位本章专属的 `T1/T2` 知识库文件并实际读取原始数据/文献/手稿。
   - `<PROJECT>/.paper/chapter-memory.md`：核对前序章节已定义的缩写/符号、已用引文与遗留伏笔。
   - `<PROJECT>/.paper/voice-profile.md`（若存在）：吸收范文的句长节奏、主语偏好与引文挂载习惯（严守**事实隔离条款**，绝不把范文案例数字带入新章）。
   - 加载对应的轨道/体裁/学科包：`tracks/{lang}/README.md` + `genres/{genre}.md` + `disciplines/{discipline}.md`。
2. **`strict` 档额外要求**：
   - 若 `.paper/meta.json` 中 `outline_confirmed` 为 `false`，先回 `brainstorming-research` 确认大纲；
   - 写前先在 `.paper/task-packets/` 与 `.paper/blueprints/` 落盘本章任务包与段落角色蓝图。

## 2. 按章节类型精准路由

| 章节类型 | 必读技能 / 手艺分册 | 核心写作门槛 |
| :--- | :--- | :--- |
| **引言 / 研究现状 / Related Work** | `evidence-driven-writing` + `references/craft/intro-axes.md` | 按 2–4 条机制/理论轴综合前人工作，禁止按作者逐篇罗列；缺引用时显式留 `[REF_NEEDED]`，绝不编造 |
| **理论框架 / 规范分析 / 史料论证** | 对应 `disciplines/{law,hss-empirical,hss-humanities}.md` | 严格遵循本学科论证范式（法教义学、假说推导或文本细读），不强套理工 IMRaD |
| **方法 / 模型 / 实验设计** | `references/craft/methods-component.md` + `tracks/en/guides/methodology-guide.md`（EN） | 按“输入 → 预处理/表示 → 核心模块（设计动机+公式+维度）→ 推理/估计 → 输出”输入到输出（input-to-output）叙事；不把实验局限塞进方法章 |
| **实验 / 实证结果与讨论** | `experiment-results-planning` + `references/craft/results-numbers.md` | 真实数据严守 `T1` 真值；模拟/规划数据必须显式标 `[PLANNING DATA]`；严格区分百分点差与相对百分比；无检验不滥写“显著” |
| **摘要（Abstract）与结论** | 对应 `genres/{journal-conf,thesis,review,proposal}.md` | **正文主体完成后再写/回写**：<br>• 中文期刊小论文摘要：250–400 字；<br>• 英文期刊/会议 Abstract：150–250 words；<br>• 中文硕博大论文摘要：800–1,500 字 + 对应英文 Abstract；<br>• 摘要不放引文、图表或正文未出现的新数字 |

## 3. 行文与去 AI 味纪律（分级治理，拒绝粗暴禁词）

正文自然度与去 AI 味统一执行 `skills/academic-deai/SKILL.md` 与 `references/craft/prose-tells-{zh,en}.md`：
- **反罗列、强因果**：每个正文段落须包含明确的因果、转折、限定或比较关系，优先连续学术段落；除参考文献或体裁明确要求的精炼贡献列表（≤3 条）外，正文不以项目符号堆砌替代论证。
- **分级治理机械套话**：避免以“在……方面/层面”起手、“首先/其次/最后/此外/综上所述”串联、空壳强调句（“值得注意的是/显而易见”）、B2 翻案套话（“不是……而是……”）与段末空洞拔高（“具有重要意义/奠定坚实基础”）；但**不搞破坏正常语义的机械一刀切**，更不把学术正文改写成口语段子。
- **保护跨度与口径一致**：引用在起草期优先使用稳定键 `[@key]`（编号制由 `scripts/cite_number.py` 冻结）或严格遵循 `meta.json` 的 `citation_style`；公式、单位、样本量与核心术语须与 `.paper/core-facts.md` 完全一致。
- **正文污染防火墙（Contamination Firewall）**：严禁将用户口头写作要求（如“写得自然点”“注意衔接”）、过程说明（“回填模板”“讨论提示”“请用户替换”）或去 AI 味审计日志混入正文文件。

## 4. 逐章闭环流程（一次只推进一章）

1. **确认本章范围**：向用户简明确认本章小节结构、依赖的 KB 资产（`KB-ID`）与目标篇幅（若已在大纲锁定且用户直接指示开写，简要汇报后直接起草）。
2. **主代理起草落盘**：将纯净正文写入目标工作稿路径（`chapters/XX-*.md` 或 `meta.json` `draft_paths` 指定位置）。
3. **写后自动化质检**：
   - 运行 `python3 scripts/gate.py write --project <PROJECT>`（自动按 `lang`、`citation_style`、`gate_profile` 调用 `thesis_scan.py` 与 `cite_number.py`）；
   - 需要精修语体时，以 `project` 模式运行 `skills/academic-deai/SKILL.md`（仅回写纯净正文，审计报告追加至 `.paper/deai-audit.md`）并用 `scripts/protected_diff.py` 核验零事实损伤。
4. **滚存跨章记忆（关键防遗忘动作）**：向 `.paper/chapter-memory.md` 追加本章 6–10 行记录（定稿路径、首现缩写/符号、已用引文 key、实报数字、遗留伏笔），并更新 `.paper/progress.md`。
5. **交付确认**：向用户展示路径、字数、门禁状态（`PASS` / `BLOCKED` / `DRAFT_ONLY`）与关键人工复核项，待用户确认后再进入下一章。
