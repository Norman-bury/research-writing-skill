# 科研写作助手（Research Writing Assistant）

本仓库为跨平台科研论文写作技能体系，面向现代前沿模型与轻量模型（`light`/`strict` 双档），支持中英文双轨、四类体裁（小论文 / 硕博大论文 / 独立综述 / 开题中期）、五大学科范式、全量无截断本地知识库审计与防遗忘建卡、分级去 AI 味、矢量图表以及 LaTeX/DOCX 交付。

## 十大核心技能地图

| 技能 | 路径 | 职责 |
| :--- | :--- | :--- |
| `using-research-writing` | `skills/using-research-writing/SKILL.md` | 总入口路由：`quick`/`project` 分流、正交参数与 `light`/`strict` 档位 |
| `kb-grounding` | `skills/kb-grounding/SKILL.md` | 全库无截断扫描、覆盖率审计（`rw.py audit-kb`）、本地 DOCX/PDF 解析（`rw.py digest`）与 `.paper/` 四件套 |
| `research-planning` | `skills/research-planning/SKILL.md` | 选题规划、大纲确认（`outline_confirmed`）、小论文→大论文结构规划与一章一班次接力 |
| `writing-chapters` | `skills/writing-chapters/SKILL.md` | 按章精准装载上下文、正文污染防火墙与滚动跨章记忆更新 |
| `literature-synthesis` | `skills/literature-synthesis/SKILL.md` | 本地库优先、多源检索与三源核验、机制轴综合与反逐篇罗列 |
| `academic-deai` | `skills/academic-deai/SKILL.md` | 风险分级三档编辑（不改/仅微调/安全重写）、中英学术重构与保护跨度校验 |
| `experiment-and-stats` | `skills/experiment-and-stats/SKILL.md` | `T1` 实验溯源、统计检验与效应量/95% CI 规范、真实与规划数据边界 |
| `figures-and-diagrams` | `skills/figures-and-diagrams/SKILL.md` | 可复现 Python 数据图、矢量优先架构图（SVG/Mermaid/TikZ/Draw.io）与隔离冷读包 |
| `peer-review-and-revision` | `skills/peer-review-and-revision/SKILL.md` | 统一门禁验证、四遍整稿审与冷读包、导师批注改稿与审稿回复 |
| `manuscript-delivery` | `skills/manuscript-delivery/SKILL.md` | 终稿首尾对齐、`rw.py cite` 冻结编号、LaTeX 与学校/期刊 `.docx` 模板交付 |

## 统一 CLI 命令（纯标准库 Python，全平台通用）

- **初始化与全量建卡**：`python3 scripts/rw.py init <PROJECT>`
- **全库覆盖率审计**：`python3 scripts/rw.py audit-kb <PROJECT>`
- **本地 DOCX/PDF 解析**：`python3 scripts/rw.py digest <FILE>`
- **统一门禁验证（三态 PASS / BLOCKED / DRAFT_ONLY）**：`python3 scripts/rw.py check <PROJECT> [--stage prepare|write|review|all] [--profile light|strict] [--submission]`
- **改前留档与保护跨度校验**：`python3 scripts/rw.py snapshot <FILE>` / `python3 scripts/rw.py diff <FILE>`
- **顺序引文校验与冻结**：`python3 scripts/rw.py cite <FILE...> --refs <PROJECT>/.paper/refs.json --style gbt7714|ieee [--check]`
- **实时项目看板**：`python3 scripts/rw.py status <PROJECT>`
- **文献三源验真**：`python3 scripts/rw.py verify-refs <candidates.json> --out <PROJECT>/.paper/verified_refs.json [--offline]`
- **仓库完整性与全量测试**：`python3 scripts/rw.py test`（底层 `scripts/check_integrity.py` + `tests/`）

## 不可违反的底线
- 绝不编造文献、DOI、法条、实验数字或统计检验结果。
- `project` 模式状态统一落在 `<PROJECT>/.paper/`，严禁把个人论文数据写进本全局技能仓库。
- 正文语义写作由主代理连续完成，保持语体与术语贯通。
- 检查未通过时修正正文或补齐材料，绝不篡改检查脚本、阈值或跳过验证。
