# 科研写作助手（Research Writing Assistant）

本仓库为多平台科研论文写作技能集，支持中英文双轨、四类体裁（小论文 / 硕博大论文 / 独立综述 / 开题中期）、五大学科范式、本地知识库接地防遗忘与分级去 AI 味。

## 核心技能地图

| 技能 | 路径 | 职责 |
| :--- | :--- | :--- |
| `using-research-writing` | `skills/using-research-writing/SKILL.md` | 总入口路由：`quick`/`project` 分流、`strict`/`light` 门禁档位、三维路由 |
| `kb-grounding` | `skills/kb-grounding/SKILL.md` | 扫描项目知识库，建立 `.paper/` 4 张记忆/风格卡（`core-facts` / `kb-index` / `chapter-memory` / `voice-profile`） |
| `paper-orchestration` | `skills/paper-orchestration/SKILL.md` | 整篇/多章项目阶段控制与 `strict`/`light` 差异化编排 |
| `brainstorming-research` | `skills/brainstorming-research/SKILL.md` | 选题立项、大纲确认与 `.paper/` 初始化 |
| `evidence-driven-writing` | `skills/evidence-driven-writing/SKILL.md` | 文献与证据驱动的引言、相关工作与综述论证 |
| `writing-chapters` | `skills/writing-chapters/SKILL.md` | 逐章起草、反罗列与分节门禁 |
| `academic-deai` | `skills/academic-deai/SKILL.md` | 风险分级、三档编辑（不改/仅微调/安全重写）、保护跨度锁定与风格校准 |
| `writing-core` | `skills/writing-core/SKILL.md` | 通用学术写作底线与手艺分册索引 |
| `literature-review` | `skills/literature-review/SKILL.md` | 文献检索、综合组织与真实性核验 |
| `experiment-results-planning` | `skills/experiment-results-planning/SKILL.md` | 实验协议、结果表与模拟数据隔离 |
| `figures-python` / `figures-diagram` | `skills/figures-python/SKILL.md`, `skills/figures-diagram/SKILL.md` | 出版级数据图与架构流程图 |
| `peer-review` / `verification` | `skills/peer-review/SKILL.md`, `skills/verification/SKILL.md` | 四遍审、冷读与交付前客观校验 |
| `latex-output` / `statistical-analysis` | `skills/latex-output/SKILL.md`, `skills/statistical-analysis/SKILL.md` | LaTeX 模板编译与统计方法规范 |

## 常用验证与门禁命令

- **初始化项目 `.paper/` 骨架**：`python3 scripts/kb_init.py <PROJECT>`
- **阶段门禁（三态 PASS / BLOCKED / DRAFT_ONLY）**：`make -C <skill> PROJECT=<PROJECT> prepare|write|review|status`
- **机械与 AI 味扫描**：`python3 scripts/thesis_scan.py <file.md> --lang zh|en --citation-style <style> --profile light|strict`
- **保护跨度零损伤校验**：`python3 scripts/protected_diff.py old.md new.md [--lock <PROJECT>/.paper/lock-terms.txt]`
- **顺序引文编号**：`python3 scripts/cite_number.py <draft.md> --refs <PROJECT>/.paper/refs.json --style gbt7714|ieee`
- **文献三源验真**：`python3 scripts/verify_literature.py <PROJECT>/.paper/candidates.json --out <PROJECT>/.paper/verified_refs.json [--offline]`
- **Skill 仓库完整性与单元测试**：`python3 scripts/check_integrity.py && python3 -m unittest discover -s tests -v`（Windows PowerShell 可用 `scripts/research_quality_gate.ps1`）

## 不可违反的底线
- 绝不编造文献、DOI、法条、实验数字或统计检验结果。
- `project` 模式统一使用 `<PROJECT>/.paper/` 保存状态，严禁把个人论文数据写进本全局技能仓库。
- 正文由主代理连续执笔，子代理仅用于独立冷读、盲评或核验。
- 检查未通过时修正正文或补齐材料，绝不篡改检查脚本或跳过验证。
