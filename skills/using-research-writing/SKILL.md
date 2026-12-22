---
name: using-research-writing
description: Use when starting any academic writing, polishing, translation, literature synthesis, thesis drafting, revision, or peer-review task in Chinese or English across STEM, medical, law, social science, or humanities disciplines
---

# 科研写作总路由（Using Research Writing）

本技能负责快速分流任务并按需加载下游模块（遵循渐进式披露，绝不一次性倾倒无关规则）。

## 1. 先分流：`quick` 快车道 vs `project` 工程流

| 模式 | 典型用户请求 | 执行路径 | 状态目录 |
| :--- | :--- | :--- | :--- |
| **`quick`（快车道）** | 单段去 AI 味、润色、中译英/英译中学术重构、单条审稿回复、快速搭大纲、单图脚本或单次文献检索 | **直接调用对应专项技能执行**，不强建 `.paper/`，不走全篇立项流程；仍须遵守零中英/中数空格与禁编造引用底线 | 无需创建（若当前目录已有 `.paper/voice-profile.md` 或 `lock-terms.txt` 可顺手参考） |
| **`project`（工程流）** | 整篇期刊/会议小论文、多章硕博大论文、小论文扩写大论文、独立综述、开题/中期报告、全稿返修与合稿交付 | 走完整五阶段生命周期：`kb-grounding` → `research-planning` → `writing-chapters` → `peer-review-and-revision` → `manuscript-delivery` | 统一落盘 `<PROJECT>/.paper/` |

## 2. 判定四项正交参数（不问显而易见的问题）

- **语言轨道 (`lang`)**：`zh`（默认中文稿）| `en`（英文 SCI/SSCI/EI/顶会）→ 按需读 `tracks/{zh,en}/README.md`（用户输入语言 ≠ 目标稿件语言）。
- **论文体裁 (`genre`)**：`journal_conf` | `thesis` | `review` | `proposal` → 按需读 `genres/{journal-conf,thesis,review,proposal}.md`。
- **学科范式 (`discipline`)**：`stem` | `medical` | `law` | `hss_empirical` | `hss_humanities` → 按需读 `disciplines/{stem,medical,law,hss-empirical,hss-humanities}.md`。
- **门禁档位 (`gate_profile`)**：
  - `light`（默认，适配 Claude / GPT / Gemini 等旗舰模型）：保留高杠杆的 `.paper/` 知识库防遗忘与风格四件套及客观硬底线脚本（`python3 scripts/rw.py check`），砍掉繁琐填表税；
  - `strict`（适配轻量/小参数模型或用户显式要求强拦截）：`thesis_scan` 启用单见型 AI 套话硬闸，并强制要求 `.paper/source-pool.md`、四遍整稿审报告、冷读包与 `Capability-use audit`。

## 3. 十大技能按需路由表

| 阶段 / 场景 | 调用技能 | 核心职责 |
| :--- | :--- | :--- |
| **Stage 0 知识库接地与审计** | `skills/kb-grounding/SKILL.md` | 全库无截断扫描、覆盖率审计（`rw.py audit-kb`）、本地 DOCX/PDF 零依赖解析（`rw.py digest`）、冲突裁决与防遗忘四件套 |
| **Stage 1 选题与大纲编排** | `skills/research-planning/SKILL.md` | 选题界定、章节大纲确认（`outline_confirmed`）、小论文→大论文结构规划、一章一班次长程接力 |
| **Stage 2 逐章起草与衔接** | `skills/writing-chapters/SKILL.md` | 按章精准装载上下文、依据体裁与手艺分册起草、正文污染防火墙、滚动跨章记忆更新 |
| **Stage 3 审校、改稿与返修** | `skills/peer-review-and-revision/SKILL.md` | 统一脚本验收（`rw.py check`）、四遍整稿审与冷读包、导师批注改稿、审稿回复与跨章联动同步 |
| **Stage 4 合稿与模板交付** | `skills/manuscript-delivery/SKILL.md` | 标题/摘要/结论终稿对齐、`rw.py cite` 冻结编号、LaTeX 与学校/期刊 `.docx` 模板交付 |
| **专项：文献检索与综述** | `skills/literature-synthesis/SKILL.md` | 本地库优先、多源检索与三源核验、机制轴综合与反逐篇罗列 |
| **专项：去 AI 味与中英重构** | `skills/academic-deai/SKILL.md` | 风险分级三档编辑、全学科中英学术重构、字节级 `rw.py diff` 防损校验、透明残留报告 |
| **专项：实验设计与统计** | `skills/experiment-and-stats/SKILL.md` | 一手 `T1` 实验溯源、统计检验与效应量/95% CI 规范、真实与规划数据边界 |
| **专项：科研图表与架构图** | `skills/figures-and-diagrams/SKILL.md` | 可复现 Python 数据图、矢量优先架构/流程图（SVG/Mermaid/TikZ/Draw.io）与盲审冷读包 |

## 4. 铁律（双档位通用）
1. **忠于本地知识库，绝不编造**：材料不全或口径矛盾时主动向作者暴露缺口并确认，严禁编造文献、DOI、法条、实验数字或统计显著性。
2. **统一 CLI 验证，不碰门禁**：所有客观校验统一通过 `python3 scripts/rw.py` 执行，三态结果只认 **`PASS` / `BLOCKED` / `DRAFT_ONLY`**；检查未过时修正文或补材料，严禁篡改脚本或阈值。
3. **正文由主代理连续执笔**：保持全篇语体、术语与叙事贯通，完章后及时滚存 `.paper/chapter-memory.md`。
