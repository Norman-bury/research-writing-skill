---
name: kb-grounding
description: Use when onboarding a paper or thesis workspace with local files - runs full-workspace scanning without truncation, audits high-signal coverage, digests local DOCX/PDF files, resolves multi-version conflicts, and builds .paper/ anti-forgetting and voice cards
allowed-tools: Read Write Edit Bash Grep
---

# 知识库接地、全量审计与防遗忘建卡（KB Grounding）

本技能是 `project` 模式的第 0 阶段：把研究者散落在本地的实验数据、精读文献、历史手稿与格式模板真正盘点清楚、读进上下文，并转成结构化外置记忆，杜绝漏扫目录、多版本数字打架以及脱离作者语感的模板腔。

## 1. 全库无截断扫描与覆盖率审计

进入工作区后，先执行统一 CLI 初始化与覆盖率审计（**不再有旧版 120 文件截断限制**）：

```bash
python3 scripts/rw.py init <PROJECT> --lang <zh|en> --genre <genre> --discipline <discipline> --profile <light|strict>
python3 scripts/rw.py audit-kb <PROJECT>
```

### 四桶资产分类与批量折叠

| 桶别 | 典型文件形态 | 写作用途 |
| :--- | :--- | :--- |
| **实验数据与源码** | 评估报表 `.csv/.xlsx/.json`、训练/分析脚本、原始日志、实验图表 | 唯一数字真值源（`T1`） |
| **文献库** | 本地全文 PDF、精读笔记 `.md/.docx`、题录 `.bib/.ris/.enw` | 支撑文献综述、对比分析与引用溯源 |
| **历史手稿与经验** | 已投/已发小论文、开题/中期报告、答辩 PPT、笔记草稿 | 支撑大论文扩写对照与作者风格锚点提取 |
| **模板与格式规范** | 学校 `.docx`/LaTeX 模板、期刊投稿须知、字数与引用规范 | 约束体裁、版式与合稿交付 |

- **全量覆盖 + 自动降噪**：所有高信号文档（`.md/.docx/.pdf/.tex/.bib/.ris/.xlsx`）在 `.paper/kb-index.md` 中**逐一登记**；超过 15 个同类散装图片或数据文件的目录自动按目录聚合计数，防止索引表被几百张散图撑爆；需排除的归档或临时目录可写入 `.paper/kb-ignore.txt`。
- **覆盖率实时可查**：随时运行 `python3 scripts/rw.py audit-kb <PROJECT>` 检查全工作区高信号文件覆盖率（`coverage_pct`）、尚未入索引的新增文件以及 `meta.json` 中漏配的 `kb_roots`。
- **信任等级硬规则（`T1 > T2 > T3 > T0`）**：
  - `T1`（最高真值）：实测原始统计表、复现源码配置、终版逐条复核报告、审定稿；
  - `T2`（高可信参考）：已核验精读文献、正式开题/中期报告、审定小论文；
  - `T3`（探索期背景）：早期试错草稿与排查笔记（**仅参考思路与教训，严禁直接抄数值**）；
  - `T0`（禁引红线）：废弃版本、mock/占位数据、已证伪口径（在 `core-facts.md` 显式拉黑）。

## 2. 资料消化工作流（真正读懂本地 Word / PDF / 数据）

列完文件路径不等于读懂知识库。建卡前必须实际消化关键原件：
1. **一键解析本地 `.docx` 与 `.pdf`**：使用 `python3 scripts/rw.py digest <file> [--out ...]`
   - `.docx` 采用纯 Python 标准库零依赖解析（同时提取段落与表格）；
   - `.pdf` 自动按 `pymupdf → pypdf → pdfplumber → pdftotext → macOS PDFKit` 降级提取文本，无需折腾复杂环境。
2. **核对多版本冲突并显式裁决**：当早期开题报告、中间日志与终版表格数字不一致时，严禁静默折中或挑最好看的数。按 `T1 > T2 > T3` 与最新复核时间戳判定唯一真值，写入 `.paper/kb-index.md` 冲突裁决表；高优先级文件仍无法化解冲突时，在 `.paper/core-facts.md` 标为 `[待作者裁决]` 并向用户汇报。

## 3. 四张外置记忆与风格卡（按需装载，防止长程遗忘）

| 卡片 | 核心职责 | 体积控制 |
| :--- | :--- | :--- |
| `.paper/core-facts.md` | **L0 常驻真值卡**：冻结核心研究问题、唯一真值数字口径、锁定术语符号（同步 `lock-terms.txt`）与 `T0` 禁引红线；每次动笔必读 | ≤ 1,200 字 |
| `.paper/kb-index.md` | **L1 按章反查知识库索引**：高信号全覆盖清单、冲突裁决表、按章写前必读清单与缺失材料备忘 | 紧凑成表 |
| `.paper/chapter-memory.md` | **L2 滚动跨章记忆**：每章完成后追加 6–10 行（首现缩写/符号、已用引文、实报数字、遗留伏笔），避免写后忘前 | 每章 6–10 行 |
| `.paper/voice-profile.md` | **知识库风格锚点卡**：从用户满意手稿或目标期刊摘 2–4 段原段 + ≤15 行可执行画像（句长节奏、主语习惯、衔接与引文挂载、零中英/中数空格）+ **硬性事实隔离条款**（只学笔触，绝不串数据） | 约 1,000–1,600 字 |

## 4. 完成出口

建卡与审计完成后，向用户汇报简明盘点结果：① 扫描文件总数与高信号覆盖率；② 发现的多版本口径冲突及裁决结果；③ 本地知识库尚缺的关键材料或文献，确认后转入 `skills/research-planning/SKILL.md`。
