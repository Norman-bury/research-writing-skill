# 科研写作助手(Research Writing Assistant)

> 📄 English version: [README_EN.md](README_EN.md) · 📜 更新日志：[CHANGELOG.md](CHANGELOG.md)

把论文写作从一次性聊天，升级为基于自有知识库、门禁可验证的工程化科研协作系统。它不只是一套写论文的SOP，也把写论文最常踩坑的经验整理成了可复用规则，包括去AI化、画出符合审美的科研图像、学术润色、综述写法以及审稿回复。  
项目面向本科生、硕博研究生与科研人员。从初版整篇论文生成演进到v5.1.0，系统完成了知识库全量审计与零依赖资料解析、统一跨平台Python CLI、十大模块瘦身重构与条件式跨平台Hook升级，覆盖从单段去AI味、中译英、润色到整篇小论文、多章硕博大论文、独立综述与开题中期的全流程协作。

---

## 为什么做v5.0.0知识库版本

在实际用AI写论文、做去AI化的过程中，各种写作Skills几乎都会撞上下面四个问题：

1. 写到后面忘前面：长论文写到第3、4章，模型开始重定义缩写、混用旧版实验数字，甚至编造未做过的消融结果；
2. 脱离你自己的资料库：本地明明有精读文献、实测表格、源码日志、已投小论文和导师批注，写出来的文字却像PPT汇报稿；
3. 去AI味变成暴力洗稿：盲目禁词导致行文口语化、删掉技术限定条件、甚至篡改公式和统计口径，或者放任中英文、中文和数字之间夹满盘古空格，又或者把原本写得很自然的段落强行改乱；
4. 门禁缺乏弹性：给轻量模型设计的繁琐填表流程，套在Claude/GPT/Gemini这类旗舰模型上全是额外负担；反过来彻底放飞，轻量模型又很容易跑偏。

踩过这些坑之后我越来越意识到，Skills本身远没有自己建立的知识库重要。这个知识库可以是你搜集的文献、做过的实验、写过的报告以及关于这篇论文的各类材料，只有把自己的知识库搭好，才写得出真正属于你的论文。我也建议你在用这套Skills之前，先把前期准备做完整：把关键文献搜全下好，把实验数据和论文信息补进知识库，把自己最在意的口径和约束整理明白告诉AI。这些工作做扎实了，后面写作会顺手很多。

---

## 这次升级为什么更好用

### 先把本地知识库盘全、读透，写到后章也不健忘、不串数

当几十份文献、多版实验表和历史草稿混在目录里时，哪怕模型读得懂单篇材料，上下文一长也容易失忆或拿错旧数。v5.1.0对知识库脚手架做了彻底补强：

- **全量无截断扫描+自动降噪**：去掉旧版120个文件的扫描上限，目录再大也不会漏扫后面的章节和文献；超过15张散装图片或数据文件的文件夹会自动折叠成一条目录汇总，不再把索引表撑爆。
- **覆盖率实时审计（`rw.py audit-kb`）**：随时检查工作区里还有哪些`.md`/`.docx`/`.pdf`/`.xlsx`高信号资料没登记进索引，以及`kb_roots`有没有漏掉新目录，知识库建没建全一眼看清。
- **零依赖直读本地Word和PDF（`rw.py digest`）**：`.docx`直接用Python标准库解析段落和表格，`.pdf`自动按`pymupdf`→`pypdf`→`pdfplumber`→`pdftotext`→macOS原生`PDFKit`依次降级提取正文，不用折腾复杂环境就能把本地文献和读书笔记喂给AI。
- **`.paper/`四张薄卡片防遗忘**：`core-facts.md`严格压在1200字以内冻结核心问题、唯一真值数字、锁定术语和禁引红线；`kb-index.md`按`T1`实测复核>`T2`审定参考>`T3`探索草稿>`T0`废弃模拟分层并记录冲突裁决；每写完一章往`chapter-memory.md`追加6–10行接力记忆；`voice-profile.md`直接摘录你满意手稿里的2–4段原段对齐语感，并附硬性事实隔离条款，只学笔触、绝不串数据。

### 任务路由分开走，不再一套流程硬套所有论文

初版把所有请求都拉进同一套整篇生成流程，改一段摘要也要先走几轮问答，写硕士大论文又容易被当成期刊短文。v5.0.0把任务模式、语言、体裁和学科彻底拆开。

只是想给一段引言去AI味、做中译英重构、润色或回一条审稿意见，直接走`quick`快车道，不用建`.paper/`，也不用来回填表；只有写整篇小论文、多章大论文、独立综述或开题中期才进入`project`工程流。中英文完全分轨，你可以用中文沟通、产出英文稿件，英文侧补齐了理工常用的IEEE/Springer/Nature/ACM顺序编号体例，与原有的APA7、MLA9、Chicago18以及中文GB/T 7714、社科著者-出版年制和法学/人文脚注各自独立，不再混用。体裁和学科也真正落地：小论文讲究紧凑聚焦（中文摘要250–400字），硕博大论文支持多章接力与小论文拆章扩写重组（中文摘要800–1500字），独立综述按机制轴对比而不是按作者记流水账；理工、医学（对齐CONSORT/STROBE/PRISMA等规范与伦理统计要求）、法学（规范解释与案例评析）、社科实证和人文思辨各自按本学科的论证骨架行文，不再把理工IMRaD生搬硬套到人文或法学论文里。

### 两档门禁开关，旗舰模型减负、轻量模型托底

在`.paper/meta.json`里设置`gate_profile`就能切换门禁强度，命令行也可以随时用`--profile`覆盖。使用Claude、GPT、Gemini这类能力较强的模型时，默认开`light`档，只保留`.paper/`记忆风格卡片和客观脚本检查（半角标点、中英/中数空格、引文顺序、保护跨度和正文防污染），跳过任务包、段落蓝图和能力审计表这类过程税。使用轻量或小参数模型时切到`strict`档，准备检查、任务包、段落蓝图、四遍自审以及单见AI套话拦截会全部打开，靠外置脚本把写作下限稳住。

### 去AI味讲克制，优先保住公式、数字和学术口径

新的去AI味模块（`academic-deai`）直接融进主流程，不再依赖静态提示词盲改。动笔前先判风险再选编辑档位：读起来本来就自然克制的段落直接判`不改`，逐字节维持原样，防止为了改而改；密集公式推导、实验参数和实测结果段只做`仅微调`，剥掉外层空壳套话；背景、综述和讨论段才做`安全重写`，遇到摘要或引言里嵌着公式与精确指标的混合段，则只改外层句式、锁死内嵌跨度。

针对中文论文里最显眼的AI排版痕迹，这套规则把“汉字与英文/缩写之间不加空格、汉字与数字之间不加空格”写进了`thesis_scan.py`的`cjkspace`硬闸（比如写`采用Transformer模型`、`包含1200条事件`、`表3汇报了`，不再夹盘古空格）。遇到两类高危学术口径陷阱也不擅自做主：把百分点差误写成百分比（如82.1%升到91.3%却写提高9.2%），或者没做统计检验却写“显著”，默认绝不替作者篡改原数，而是放进人工复核清单提醒你自己拍板。改完之后由`protected_diff.py`逐字节比对数字、单位、公式、引文键和锁定术语，确认零损伤；在整篇项目里润色时，改动说明和复核清单只追加到`.paper/deai-audit.md`，绝不污染论文正文文件。

### 模块瘦身、统一Python CLI与零噪音跨平台Hook

v5.1.0把之前21个容易互相打架的新旧技能收口为10个边界清晰的模块（总路由、知识库接地、选题规划、逐章起草、文献综合、分级去AI味、实验统计、图表冷读、审校返修、模板交付），清掉了旧版硬编码conda环境名、固定统计软件等历史包袱，并补齐了Word(`.docx`)与LaTeX双交付以及导师批注/审稿意见跨章同步改稿流程。

工具层用纯标准库Python脚本`scripts/rw.py`彻底取代了`Makefile`和零散的`.sh`/`.ps1`脚本，macOS、Linux、Windows和云端沙箱都能直接跑；改稿前支持`rw.py snapshot`自动滚动留存最近5份快照，改完用`rw.py diff`一键校验公式和数字有没有被动过。`hooks/run-hook.cmd`也重写成了真正的三端兼容脚本，非论文项目静默退出、零上下文打扰，只有在检测到`.paper/meta.json`的论文目录里才会注入轻量交接卡并做极速格式快检。

### 科研绘图、文献验真与排版衔接

数据图优先通过`figures-and-diagrams`生成本地可复现的Python脚本绘制，架构图和流程图优先采用可编辑矢量方案（SVG/Mermaid/TikZ/Draw.io）或结构化生图提示词，定稿前用`rw.py coldread`只抽图和图题做盲审冷读。文献方面提供`scholar_search.py`多库检索和`rw.py verify-refs`三源验真（Crossref/OpenAlex/Semantic Scholar，无外网支持`--offline`结构校验，绝不伪造已核验状态）；顺序编码制论文起草期用稳定键`[@key]`，多章大论文支持联合顺序校验不误报编号重置，定稿由`rw.py cite`按首次出现顺序自动赋号并生成参考文献表。

---

## 适用平台与安装

### 国内Agent平台（压缩包直接导入，最省事）

目前国内主流支持Skills机制的平台（如豆包、扣子/Coze、Trae、Qoder以及各类桌面Agent客户端）基本都支持直接上传技能压缩包：

1. 在GitHub仓库右上角点击`Code`→`Download ZIP`下载仓库压缩包；
2. 打开平台的「技能/Skills管理」界面，选择本地导入压缩包即可生效；
3. 如果所用平台要求ZIP解压后的第一层目录直接就是`SKILL.md`，先解压下载好的包，进入`research-writing-skill/`目录，把里面的全部文件重新打成一个ZIP再上传。

### 主流CLI与IDE编程代理

| 平台 | 最新接入方式 | 说明文档 |
| :--- | :--- | :--- |
| OpenCode | 克隆到`~/.config/opencode/skills/research-writing-skill`，或在`opencode.json`的`plugin`数组加入`research-writing-assistant@git+https://github.com/Norman-bury/research-writing-skill.git` | [.opencode/INSTALL.md](.opencode/INSTALL.md) |
| Claude Code | 按插件目录加载（自动读取`.claude-plugin/plugin.json`和`SessionStart`Hook），或放进全局`skills/`目录 | `.claude-plugin/plugin.json` |
| Cursor | 通过`.cursor-plugin/plugin.json`与`hooks/hooks-cursor.json`启用，或在项目规则里引入`SKILL.md` | `.cursor-plugin/plugin.json` |
| Codex | 克隆后将`skills/`软链接至`~/.agents/skills/research-writing`，重启Codex即可发现 | [.codex/INSTALL.md](.codex/INSTALL.md) |
| Gemini CLI | 项目根目录保留`GEMINI.md`即可自动加载入口路由 | `GEMINI.md` |
| 其他平台 | 直接克隆到论文目录旁，对话开头让AI先读仓库根目录的`SKILL.md`或`AGENTS.md` | `SKILL.md`/`AGENTS.md` |

命令行克隆仓库：

```bash
git clone https://github.com/Norman-bury/research-writing-skill.git
```

---

## 两种常见用法

### 场景A：单段快修（去AI味、润色、中译英、回审稿意见）

不需要初始化项目目录，直接把段落和要求发给AI即可。比如你可以这样说：“按`academic-deai`把这段中文引言的AI味去掉，清掉中英和数字之间的空格，所有公式、数值和引文原样锁死，需要我核对的地方单独列出来。”或者把中文实验笔记直接丢给AI，让它按IEEE或APA7语域重构成英文段落。如果原段本身已经自然克制，AI会直接给`不改`结论，不会硬着头皮洗稿。

### 场景B：写整篇小论文、硕博大论文或独立综述

整篇写作不用背命令，按下面四个步骤和AI配合就行，脚本都可以让AI替你跑：

第一步是把自己的论文资料归拢到一个文件夹里，文献PDF和笔记、实验CSV和源码、之前写过的小论文或开题报告、导师批注、学校模板都可以直接放进去。资料越全，后面写出来的内容越贴合你自己的研究。

第二步是建好`.paper/`记忆和风格卡，并把本地资料全量盘点清楚。可以直接让AI扫描你的论文目录，也可以先运行统一CLI命令：

```bash
# 全量扫描并初始化 .paper/ 四件套（无120文件截断，自动折叠大散图目录）
python3 scripts/rw.py init /path/to/your-paper --lang zh --genre thesis --discipline stem --profile light

# 检查全库高信号文件覆盖率与漏配目录
python3 scripts/rw.py audit-kb /path/to/your-paper

# 零依赖提取本地 .docx（含表格）或 .pdf 文本供AI精读
python3 scripts/rw.py digest /path/to/your-paper/notes.docx
```

运行后论文目录下会多出`.paper/`文件夹，并自动把目录里的资料登记进`kb-index.md`。花几分钟和AI核对三件事：把唯一真值数字、核心术语和禁引红线写进`core-facts.md`；把废弃草稿或模拟文件标成`T0`，多版本冲突的数字定好以哪份为准；从自己写过的好段落或目标期刊样文里挑2–4段放进`voice-profile.md`，确认章节大纲后把`meta.json`里的`outline_confirmed`改成`true`。

第三步是逐章起草与记忆接力。每次只推进一章（大论文可以按小节推进）。写之前AI会先读`core-facts.md`、`chapter-memory.md`、`voice-profile.md`以及本章对应的`T1`/`T2`原始资料，再把纯净正文写进`chapters/`（或你指定的目录）。你审阅确认这一章后，AI把本章首现的缩写、符号、引文和实报数字记进`chapter-memory.md`，再进入下一章。

第四步是跑门禁、做去AI味与交付终稿。写完章节或全稿合拢时，用统一CLI一键检查是否达标（只输出`PASS`、`BLOCKED`、`DRAFT_ONLY`三种状态，状态落盘到`.paper/state.json`）：

```bash
# 一键阶段门禁与状态看板（自动读取 .paper/meta.json 的语种、引用体例和 light/strict 档位）
python3 scripts/rw.py check /path/to/your-paper --stage all
python3 scripts/rw.py status /path/to/your-paper

# 改稿/去AI味前自动滚动留档（保留最近5份），改后一键校验公式/数字/引文/锁定术语零损伤
python3 scripts/rw.py snapshot /path/to/your-paper/chapters/01-intro.md
python3 scripts/rw.py diff /path/to/your-paper/chapters/01-intro.md

# 多章顺序引文校验或按首次出现冻结为 [1][2]... 并生成参考文献表
python3 scripts/rw.py cite chapters/01-intro.md --refs /path/to/your-paper/.paper/refs.json --style gbt7714 --out numbered.md --bib refs.md

# 文献三源联网验真（无外网时加 --offline 仅做结构检查）
python3 scripts/rw.py verify-refs /path/to/your-paper/.paper/candidates.json --out /path/to/your-paper/.paper/verified_refs.json

# 运行本Skill仓库的静态防污染自检与全量单元测试
python3 scripts/rw.py test
```

全部检查通过后，有LaTeX模板的可以直接导出到`latex-templates/`编译；交Word稿的把干净正文贴进学校`.docx`模板，或用`pandoc draft.md --reference-doc=template.docx -o draft.docx`转换后，在Word里做最后一遍目录域、页眉页脚和交叉引用核对。

---

## 图表示例（真实产物）

数据结果图由`figures-and-diagrams`生成Python脚本在本地绘制，方便调整样式和复核数据：

<p align="center">
  <img src="img/python-miou-comparison.png" alt="本地Python绘图示例：验证集mIoU对比" width="48%">
  <img src="img/python-training-loss-comparison.png" alt="本地Python绘图示例：训练损失对比" width="48%">
</p>

流程图、模型结构图和机制图优先由`figures-and-diagrams`输出矢量图或结构化提示词绘制：

<p align="center">
  <img src="img/gemini-federated-calibration-diagram.png" alt="图示示例：联邦校准流程" width="48%">
  <img src="img/gemini-mask2former-decoder-diagram.png" alt="图示示例：Mask2Former解码机制" width="48%">
</p>

---

## 使用边界

1. 绝不编造文献、DOI、法条、实验数字或统计结果，缺材料时会显式标占位等待补充；
2. 过程工作稿默认以Markdown或LaTeX保存，方便版本管理与脚本校验，Word的最终排版样式和域更新建议放在定稿阶段处理；
3. 脚本检查、图表冷读和四遍自审用来帮你挡掉低级错误，但论文的科学结论与投稿责任仍需要作者本人最终把关。

---

## 仓库目录速览

```text
research-writing-skill/
├── SKILL.md / AGENTS.md / CLAUDE.md / GEMINI.md   # 多平台入口
├── CHANGELOG.md                                   # 完整版本记录
├── .claude-plugin/  .cursor-plugin/  .codex/  .opencode/
├── hooks/                    # 三端兼容条件Hook（非论文目录静默退出）
├── skills/                   # 10个模块化技能（路由、知识库接地、规划、起草、综述、去AI味、实验、绘图、审校、交付）
├── tracks/                   # 中英双轨写作与7种引用体例指南
├── genres/                   # 小论文/硕博大论文/独立综述/开题中期体裁指南
├── disciplines/              # 理工/医学/法学/社科实证/人文思辨学科范式
├── templates/project-init/   # <项目>/.paper/通用初始化模板
├── references/               # 写作手艺分册(craft/)与外部参考来源(sources/)
├── scripts/                  # 统一纯标准库Python CLI(rw.py)与建库、解析、扫描、编号、防损、验真脚本
├── tests/                    # 自动化单元测试(运行 python3 scripts/rw.py test 验证)
├── regression/cases/         # 中英跨学科去AI味回归用例
├── latex-templates/          # 放置学校或期刊LaTeX模板
└── img/                      # 图表示例与交流群二维码
```

---

## 交流讨论与致谢

使用过程中如果想交流论文结构、知识库整理、去AI味经验、图表绘制或模板适配，欢迎加入科研写作讨论群：

QQ群：827924233

<p align="center">
  <img src="img/qq-research-writing-group.jpg" alt="科研写作讨论群QQ群" width="260">
</p>

本仓库的部分写作规范与参考材料借鉴并致谢Princeton ZLab(CC-BY-4.0)、于静老师公开课及社区开源学术写作项目，完整署名与许可见[references/sources/ATTRIBUTION.md](references/sources/ATTRIBUTION.md)。

---

## 版本

- 版本：5.1.0
- 更新日期：2026-12-22
