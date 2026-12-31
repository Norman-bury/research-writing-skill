# 科研写作助手(Research Writing Assistant)

> 📄 English version: [README_EN.md](README_EN.md) · 📜 更新日志：[CHANGELOG.md](CHANGELOG.md)

这是一套配合本地知识库和Python脚本使用的论文写作Skill，适合本科生、硕博研究生和科研人员。和只靠一段长提示词直接生写不同，它先把你本地的文献、实验数据和旧稿理进索引、靠本地文件防长文遗忘，再用脚本检查格式和数字有没有改错。单段润色改写、整篇期刊小论文和多章硕博大论文都能用。

---

## 为什么从提示词转向本地知识库

拿AI真正写长论文时，最容易碰到的麻烦很具体。聊到第三、四章，模型开始忘掉前面定义的缩写、混用早期草稿里的旧数字，甚至顺手编出没跑过的实验。硬盘里明明放着文献PDF、实测表格和导师批注，AI却经常漏看一半目录，或者缺依赖打不开Word和PDF。改去AI味时，盲目禁词又容易改坏公式和统计口径，反倒把中文里中英文和数字间夹空格这类显眼痕迹留了下来。

自己拿它写过几章之后很明确：Skill只是把流程固定下来，真正决定能不能交稿的还是你自己收齐的本地材料。文献下载齐、实验表和口径理清楚，再让AI照着写才靠谱。

---

## 核心特点

### 1. 本地知识库：不漏扫、能直读、写后不忘

扫描取消了早期120个文件的上限，几百份资料的大论文目录也能扫全；存放大量实验图或中间数据的子目录会自动折叠成一行汇总，不撑爆索引表。随时跑`rw.py audit-kb`，就能查重要文件（PDF文献、实验表、旧稿等）有没有漏扫或漏配目录。

很多人的笔记和原件存成Word或PDF，AI工具常因缺依赖打不开。内置的`rw.py digest`用纯Python标准库直接读`.docx`里的段落和表格，读`.pdf`时按本机已有解析库、`pdftotext`或macOS自带`PDFKit`依次降级，不用折腾环境就能直接让AI读到原件内容。

项目统一在`.paper/`目录维护四个轻文件，不靠聊天窗口硬记。`core-facts.md`（1200字内）定死研究问题、核定数字和术语禁引红线。`kb-index.md`按章反查本地资料，用`T1`到`T0`标出可信度，多版本数字冲突时先在冲突表定唯一真值。每写完一章往`chapter-memory.md`补6到10行，记下首现缩写、已用引文和实报数字，开新会话直接接上。`voice-profile.md`贴入2到4段你自己满意的原稿或目标期刊样文对齐文风，同时写明只学写法、不带入样文数据。

### 2. 按任务和模型切换，省掉多余步骤

改一段摘要和写三万字硕博大论文不走同一套流程。日常单段去AI味、润色或中译英重构直接走`quick`模式，不用建`.paper/`，发段落就能改。写整篇小论文、多章大论文、独立综述或开题中期再开`project`模式。

中英文分轨，可以用中文聊思路，直接写英文稿。英文支持IEEE顺序编号与APA7、MLA9和Chicago18，中文支持GB/T 7714、著者-出版年制和法学人文脚注。体裁和学科也按各自习惯走：小论文紧凑聚焦，大论文支持按章接力和小论文拆章扩写，独立综述按方法路线或研究主题对比。医学对齐CONSORT与STROBE等规范及效应量要求，法学和人文按规范解释或史料细读展开，不把理工科IMRaD套到全学科。

检查强度在`.paper/meta.json`里通过`gate_profile`按模型切换（命令行也可传`--profile`）。用Claude、GPT或Gemini等强模型时默认走`light`档，只留`.paper/`记录和基础脚本检查，省掉填表步骤；用轻量模型时切到`strict`档，自动开启更严的套话检查、来源核对、四遍整稿审和图表单独检查，靠脚本把常见低级错误挡住。

### 3. 去AI味先保公式和数字，不乱改通顺段落

`academic-deai`动笔前先按段落事实风险分级：本来就通顺正常的段落直接跳过不改，避免画蛇添足；密集公式、实验参数和定量结果只微调外围衔接句，不动里面的公式和数值；背景、综述和讨论段才做较大幅度重写，摘要或引言里嵌着公式和指标的段落也只改外围句法、锁住里面的公式与数字。

中文正文里汉字与英文缩写或数字之间不留半角空格（写`采用Transformer模型`、`包含1200条事件`、`表3汇报了`），直接列为脚本必查项。遇到把百分点差错写成相对百分比，或者未做统计检验却写显著这两类问题，不擅自改数，统一列进人工复核清单。改前用`rw.py snapshot`自动备份（保留最近5份），改后用`rw.py diff`逐字核对公式与LaTeX命令、数值单位、引文键和锁定术语有没有被改坏。整篇项目里改动记录只写进`.paper/deai-audit.md`，不混进正文。

### 4. 10个模块、单入口脚本与无打扰Hook

旧版21个容易互相冲突的模块精简合并成了10个，清掉了固定conda环境名和特定统计软件的旧限制，补齐了学校Word(`.docx`)模板交付，以及改导师批注和审稿意见时联动检查其他章节的流程。

所有工具统一收进纯Python标准库脚本`scripts/rw.py`，取代原来的`Makefile`和零散shell脚本，macOS、Linux、Windows和云端沙箱都能直接跑，进度和检查结果统一落到`.paper/state.json`。扫描和引文脚本自动避开Markdown表格、引用块、关键词行和多子图长图注，支持多章合并检查引文编号不误报重置。`hooks/run-hook.cmd`三端兼容，只在含`.paper/meta.json`的论文目录里生效，自动带上项目上下文和基础格式检查，普通目录静默退出不打扰。

数据图优先生成本地可复现的Python脚本，流程图和架构图优先输出矢量格式（如SVG或Mermaid）或画图提示词，定稿前可用`rw.py coldread`抽离图和图题单独检查。文献支持多库检索、三源联网核验（离线加`--offline`只做结构检查，绝不伪造已核验状态）以及按首次出现顺序生成最终编号。

---

## 安装方式

### 国内Agent平台（直接导入ZIP压缩包）

不熟悉终端操作，或者平时用豆包、扣子/Coze、Trae、Qoder等支持Skills的客户端，可以直接上传压缩包：

1. 在GitHub仓库右上角点击`Code`→`Download ZIP`下载仓库；
2. 打开平台的技能管理页面，选择本地导入压缩包即可；
3. 如果所用平台要求压缩包解压后第一层直接包含`SKILL.md`，先解压进入`research-writing-skill/`目录，将内部文件重新打包为ZIP再上传。

### 主流CLI与IDE编程工具

| 平台 | 接入方式 | 参考说明 |
| :--- | :--- | :--- |
| OpenCode | 克隆到`~/.config/opencode/skills/research-writing-skill`，或在`opencode.json`的`plugin`数组添加`research-writing-assistant@git+https://github.com/Norman-bury/research-writing-skill.git` | [.opencode/INSTALL.md](.opencode/INSTALL.md) |
| Claude Code | 按插件目录加载（自动启用`.claude-plugin/plugin.json`与条件Hook），或放进全局`skills/`目录 | `.claude-plugin/plugin.json` |
| Cursor | 通过`.cursor-plugin/plugin.json`与`hooks/hooks-cursor.json`启用，或在项目规则中引入`SKILL.md` | `.cursor-plugin/plugin.json` |
| Codex | 克隆后将`skills/`软链接至`~/.agents/skills/research-writing`，重启即可识别 | [.codex/INSTALL.md](.codex/INSTALL.md) |
| Gemini CLI | 工作区根目录保留`GEMINI.md`即可自动加载入口路由 | `GEMINI.md` |
| 其他平台 | 克隆到论文目录旁，对话开头让AI先读取根目录的`SKILL.md`或`AGENTS.md` | `SKILL.md`/`AGENTS.md` |

命令行克隆：

```bash
git clone https://github.com/Norman-bury/research-writing-skill.git
```

---

## 怎么用

### 场景A：单段快修

不用初始化项目文件，直接把段落和要求发给AI。比如让它按`academic-deai`去掉中文引言的AI味、清掉中英和数字间的空格并锁住公式与数值，或者把中文实验笔记按IEEE或APA7的英文论文写法改写。原段本来就通顺正常时，AI会直接跳过不改。

### 场景B：整篇小论文、硕博大论文或独立综述

动笔前先把文献PDF与笔记、实验数据与源码、历史手稿和学校模板收进同一个论文目录，再按下面步骤推进（命令都可以直接让AI代跑）：

```bash
# 1.全量扫描并初始化.paper/四个文件，再查一次重要文件覆盖率
python3 scripts/rw.py init /path/to/your-paper --lang zh --genre thesis --discipline stem --profile light
python3 scripts/rw.py audit-kb /path/to/your-paper

# 2.需要AI直接读本地Word或PDF原件时，一键提取正文与表格
python3 scripts/rw.py digest /path/to/your-paper/notes.docx
```

接着花几分钟与AI核对三件事：在`core-facts.md`锁定唯一真值数字和术语，在`kb-index.md`把废弃或模拟文件标成`T0`并裁决多版本冲突，在`voice-profile.md`放进2到4段满意样文；大纲定好后把`meta.json`里的`outline_confirmed`改为`true`。

确认大纲后每次推进一章，完章更新`chapter-memory.md`再写下一章。阶段检查、改前备份比对与定稿编号统一通过`rw.py`执行：

```bash
# 3.阶段检查与进度查看（自动读取meta.json的语种、体例与light/strict档位）
python3 scripts/rw.py check /path/to/your-paper --stage all
python3 scripts/rw.py status /path/to/your-paper

# 4.精修或改稿前自动备份，改后核对公式、数字、引文键和锁定术语有没有改坏
python3 scripts/rw.py snapshot /path/to/your-paper/chapters/01-intro.md
python3 scripts/rw.py diff /path/to/your-paper/chapters/01-intro.md

# 5.多章合并检查引文顺序，或定稿时按首次出现生成[1][2]...和参考文献表
python3 scripts/rw.py cite chapters/01-intro.md --refs /path/to/your-paper/.paper/refs.json --style gbt7714 --out numbered.md --bib refs.md

# 6.文献三源核验（离线加--offline只做结构检查）与本仓库自检
python3 scripts/rw.py verify-refs /path/to/your-paper/.paper/candidates.json --out /path/to/your-paper/.paper/verified_refs.json
python3 scripts/rw.py test
```

检查全部通过后，用LaTeX模板的将学校或期刊模板放进`latex-templates/`即可生成可编译工程；交Word稿的将干净正文贴进官方`.docx`模板，或经`pandoc draft.md --reference-doc=template.docx -o draft.docx`转换后，在Word里核对目录域、页眉页脚与交叉引用。

---

## 图表示例（真实产物）

数据结果图由`figures-and-diagrams`生成本地Python脚本绘制，便于复核数据与微调配色：

<p align="center">
  <img src="img/python-miou-comparison.png" alt="本地Python绘图示例：验证集mIoU对比" width="48%">
  <img src="img/python-training-loss-comparison.png" alt="本地Python绘图示例：训练损失对比" width="48%">
</p>

流程图、模型架构图与机制图优先由`figures-and-diagrams`输出矢量格式或画图提示词绘制：

<p align="center">
  <img src="img/gemini-federated-calibration-diagram.png" alt="图示示例：联邦校准流程" width="48%">
  <img src="img/gemini-mask2former-decoder-diagram.png" alt="图示示例：Mask2Former解码机制" width="48%">
</p>

---

## 使用边界与目录速览

使用前先说清楚三条边界。第一，绝不编造文献、DOI、法条、实验数字或统计检验结果，缺材料时显式留空等待补充。第二，过程工作稿默认采用Markdown或LaTeX以方便版本追踪与脚本检查，Word的最终版式与域更新留到定稿阶段处理。第三，脚本检查、图表单独检查与四遍自审用来挡掉机械失误和口径疏漏，论文的科学结论与学术责任还是得作者自己把关。

```text
research-writing-skill/
├── SKILL.md / AGENTS.md / CLAUDE.md / GEMINI.md   # 多平台入口
├── CHANGELOG.md                                   # 版本演进记录
├── .claude-plugin/  .cursor-plugin/  .codex/  .opencode/
├── hooks/                    # 三端兼容条件Hook（非论文目录静默退出）
├── skills/                   # 10个模块化技能（路由、知识库、规划、起草、综述、去AI味、实验、绘图、审校、交付）
├── tracks/                   # 中英双轨写作与7种引用体例指南
├── genres/                   # 小论文、硕博大论文、独立综述、开题中期体裁指南
├── disciplines/              # 理工、医学、法学、社科实证、人文思辨学科范式
├── templates/project-init/   # <项目>/.paper/通用初始化模板
├── references/               # 写作手艺分册(craft/)与外部参考来源(sources/)
├── scripts/                  # 统一纯标准库Python脚本(rw.py)与扫描、编号、比对、核验工具
├── tests/                    # 自动化单元测试（运行python3 scripts/rw.py test验证）
├── regression/cases/         # 中英跨学科去AI味回归用例
├── latex-templates/          # 放置学校或期刊LaTeX模板
└── img/                      # 图表示例与交流群二维码
```

---

## 交流讨论与致谢

使用过程中如果想交流论文结构、知识库整理、去AI味校准、图表绘制或模板适配，欢迎加入科研写作讨论群：

QQ群：827924233

<p align="center">
  <img src="img/qq-research-writing-group.jpg" alt="科研写作讨论群QQ群" width="260">
</p>

本仓库的部分写作规范与参考材料借鉴并致谢Princeton ZLab(CC-BY-4.0)、于静老师公开课及社区开源学术写作项目，完整署名与许可见[references/sources/ATTRIBUTION.md](references/sources/ATTRIBUTION.md)。
我的开源项目已链接认可 LINUX DO 社区

---

## 版本

- 版本：5.1.0
- 更新日期：2026-12-22
