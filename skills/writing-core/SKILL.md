---
name: writing-core
description: Use when writing or revising academic prose across disciplines - provides general paragraph construction, rhythm guardrails, typography conventions, and pointers to craft booklets and academic-deai
---

# 核心学术写作规范（Writing Core）

本技能定义中英文学术正文的通用书写底线（段落构建、句段节奏、排版纪律与手艺分册路由）。

> **职责分工**：当任务涉及主动去 AI 味、降机械感、风险分级三档编辑（`不改` / `仅微调` / `安全重写`）或生成透明残留审计报告时，直接调用 **`skills/academic-deai/SKILL.md`** 执行，本技能提供底层写作与节奏原则支撑。

## 一、学术正文基本底线
1. **信息保全优先于表面精炼**：去冗余不等于砍信息。保留研究对象、数据边界、实验/样本条件、统计口径与结论限定；若改短导致口径悬空，必须恢复限定。
2. **连续论证优于列表堆砌**：每段围绕一个中心命题推进（主题句 → 证据/机制支撑 → 边界或承接收束）。除参考文献、算法步骤、参数清单或体裁明确要求的贡献列表（≤3 条）外，正文默认写成连贯段落。
3. **压顶界（防过矫正）**：
   - 管顺畅，不推向口语化或网文段子；
   - 合法的长限定句不是病，优先补气口与明确逻辑主语，不机械切碎；
   - 机器扫描只是粗筛，最终以人声朗读的自然度与学科语域为准；**零命中不等于好文字**。
4. **对齐作者风格锚点**：若项目存在 `<PROJECT>/.paper/voice-profile.md`，优先对齐用户范文的句长节奏、叙事主语与引文挂载习惯，同时严守事实隔离条款。

## 二、排版与符号纪律
- **中文正文无中英/中数空格（硬底线）**：中文字符与英文单词/缩写、阿拉伯数字之间**一律不加空格**（如`基于CNN网络`、`共1200条样本`、`表3结果`），杜绝典型的AI盘古空格痕迹；数字与SI单位间按目标模板统一，但与前后中文间绝不留空。
- **中文标点规范**：严禁混用半角逗号`,`、分号`;`、冒号`:`（公式、代码、URL/DOI、英文专名内除外）。
- **正文视觉克制**：段落之间空一行；正文不滥用加粗（`**...**`）或斜体装饰；标题层级严格连续不跳级。
- **跨章术语与符号唯一**：同一概念与数学符号全文统一，锁定在 `<PROJECT>/.paper/core-facts.md` 与 `.paper/chapter-memory.md`（若适用）。

## 三、手艺分册按需加载（`references/craft/`）

| 写作场景 | 加载分册 |
| :--- | :--- |
| 引言 / 综述 / 研究现状 | `references/craft/intro-axes.md` |
| 方法 / 模型 / 算法设计 | `references/craft/methods-component.md` |
| 实验结果 / 数值报告 / 讨论 / 摘要 | `references/craft/results-numbers.md` |
| 中文 AI 味识别细则 | `references/craft/prose-tells-zh.md` |
| 英文 AI 味识别细则 | `references/craft/prose-tells-en.md` |
| 中文句段节奏终审 | `references/craft/rhythm-zh.md` |
| 图表设计与冷读自检 | `references/craft/figures-coldread.md` |
| 审稿回复与返修 | `references/craft/reviewer-response.md` |
| 长程思考与跨章结构护栏 | `skills/writing-core/references/thesis-deai-and-thinking.md` |

## 四、工具链联动
- 机械扫描：`scripts/thesis_scan.py <file.md> --lang zh|en --citation-style <style> --profile light|strict`
- 保护跨度零损伤校验：`scripts/protected_diff.py old.md new.md [--lock <PROJECT>/.paper/lock-terms.txt]`
- 顺序引文编号：`scripts/cite_number.py <draft.md> --refs <PROJECT>/.paper/refs.json --style gbt7714|ieee`
- 阶段门禁：`scripts/gate.py prepare|write|review|status --project <PROJECT>`
