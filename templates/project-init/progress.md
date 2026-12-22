# 项目写作进度与状态记录

> 机器状态以 `.paper/state.json` 为准（运行 `python3 scripts/rw.py status <PROJECT>` 查看实时三态与各章阶段）；本文件供人类快速扫视进度与复盘备注。

## 当前状态
- **当前阶段**：`prepare` / `write` / `review` / `deliver`
- **门禁档位**：`light`（或 `strict`）
- **总状态（三态）**：`DRAFT_ONLY`（由 `python3 scripts/rw.py check <PROJECT>` 更新）

## 章节进度

| 章节工作稿 | 目标字数 | 阶段（`planned/drafted/verified`） | 用户确认 | 备注 |
| :--- | :---: | :---: | :---: | :--- |
| `chapters/01-introduction.md` | 2500 | `planned` | 未确认 | |
| `chapters/02-related-work.md` | 2500 | `planned` | 未确认 | |
| `chapters/03-methodology.md` | 3000 | `planned` | 未确认 | |
| `chapters/04-experiments.md` | 3500 | `planned` | 未确认 | |
| `chapters/05-conclusion.md` | 1000 | `planned` | 未确认 | |

## 阶段检查留痕
- 全库覆盖审计（`rw.py audit-kb`）：待运行
- 大纲确认（`meta.json` `outline_confirmed`）：待确认
- 去 AI 味审计（`.paper/deai-audit.md`）：待记录
- 能力使用审计（`strict` 档审校前须在文末新增 `### Capability-use audit` 小节并实填；`light` 档可省略）：待记录
