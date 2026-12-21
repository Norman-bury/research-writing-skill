# APA 7 格式指南

## 用途

当英文论文需要按照 APA 7 格式排版、引用和生成参考文献时，使用本文件。若用户需要正式提交级别的格式合规，应结合最新 APA 官方说明再次核对细节。

不要复制示例中的占位 DOI 或短链接。只能使用已核实的 DOI、稳定官方 URL，或在无法核实时不写 URL/DOI。

## 论文整体格式

除非用户或作业另有要求：

- 使用清楚的 APA-style section headings。
- 完整论文应包含 title、abstract、keywords、main text 和 references。
- 使用简洁、正式、非歧视性语言。
- 正文使用 author-date citations。
- 参考文献列表只包含正文引用过的作品。
- 图书参考文献不写出版地。
- DOI 写成 URL 格式，如 `https://doi.org/...`；不要写 `DOI:`，也不要使用旧式 `http://dx.doi.org/...`。

## 标题层级

格式化完整论文时使用 APA 7 标题层级：

1. Level 1: Centered, Bold, Title Case Heading
2. Level 2: Flush Left, Bold, Title Case Heading
3. Level 3: Flush Left, Bold Italic, Title Case Heading
4. Level 4: Indented, Bold, Title Case Heading, Period. Text begins on the same line.
5. Level 5: Indented, Bold Italic, Title Case Heading, Period. Text begins on the same line.

普通 Markdown 输出中，可用 `#`、`##` 和 `###` 保留层级，除非用户要求 Word 样式排版。

## 正文引用

APA 7 使用 author-date citation。

- 一位作者，括号引用：`(Smith, 2020)`
- 一位作者，叙述引用：`Smith (2020)`
- 两位作者，括号引用：`(Smith & Lee, 2021)`
- 两位作者，叙述引用：`Smith and Lee (2021)`
- 三位及以上作者：`(Smith et al., 2022)` 或 `Smith et al. (2022)`
- 直接引语：`(Smith, 2020, p. 15)`
- 页码范围引语：`(Smith, 2020, pp. 15-16)`
- 无日期：`(Organization Name, n.d.)`

三位及以上作者从第一次引用起使用 `et al.`。

## 参考文献列表规则

- 标题写作 `References`。
- 只包含正文引用过的来源。
- 每个正文引用都必须有对应参考文献条目。
- 按第一作者姓氏或机构作者名称字母顺序排列。
- 名字使用 initials。
- 20 位以内作者全部列出。
- 21 位及以上作者列出前 19 位，加省略号，再列最后一位作者。
- 文章、章节、报告和网页标题使用 sentence case。
- 期刊标题使用 title case。
- 图书标题、期刊标题、卷号和报告标题斜体。
- 不写出版社所在地。
- DOI 经核实后加入。
- 不得编造 DOI、期号、页码范围或 URL。

## 常见参考文献格式

### 期刊论文

```text
Author, A. A., & Author, B. B. (Year). Title of the article: Subtitle begins with a capital letter. Journal Title, volume(issue), page-page. https://doi.org/xxxxx
```

正文引用：

```text
(Author & Author, Year)
Author and Author (Year)
```

三位及以上作者：

```text
(Author et al., Year)
Author et al. (Year)
```

### 报纸或杂志文章

```text
Author, A. A. (Year, Month Day). Title of the article. Newspaper or Magazine Title. URL
```

只有当论文研究媒体、公共话语、时事，或学术来源无法充分覆盖某一事实事件时，才将此类来源作为核心证据。

### Preprint

```text
Author, A. A., Author, B. B., & Author, C. C. (Year). Title of the article. Preprint Repository. https://doi.org/xxxxx
```

除非能确认已经同行评审，否则将 preprint 视为未同行评审来源。

### Blog Post

```text
Author, A. A. (Year, Month Day). Title of the blog post. Blog Name. URL
```

避免将 blog post 作为核心学术证据。

### 图书

```text
Author, A. A. (Year). Title of the book: Subtitle begins with a capital letter. Publisher. https://doi.org/xxxxx
```

没有 DOI 时省略 DOI。

### 编辑书章节

```text
Author, A. A. (Year). Title of chapter. In E. E. Editor & F. F. Editor (Eds.), Title of the book (pp. xx-xx). Publisher. https://doi.org/xxxxx
```

### 词典或百科条目

```text
Author or Organization. (Year). Entry title. In Title of dictionary or encyclopedia. URL
```

无日期时：

```text
Author or Organization. (n.d.). Entry title. In Title of dictionary or encyclopedia. URL
```

谨慎使用 Wikipedia，通常不要作为核心学术证据。

### 政府或机构报告

```text
Organization Name. (Year). Title of report. Publisher or Parent Agency. URL
```

当机构作者同时也是 publisher 时，按 APA 7 规则避免重复写 publisher。

### 有个人作者的报告

```text
Author, A. A., Author, B. B., & Author, C. C. (Year). Title of report. Organization Name. URL
```

### Ethics Code 或 Professional Guideline

```text
Organization Name. (Year). Title of code or guideline. URL
```

### Conference Session 或 Presentation

```text
Author, A. A., Author, B. B., & Author, C. C. (Year, Month Day-Day). Title of contribution [Conference session]. Conference Name, Location. URL
```

已出版会议论文应按 APA 7 的 conference proceedings 或 published conference paper 规则处理；若任务需要精确格式，应核对最新 APA 官方说明或目标期刊要求。

### 已出版 dissertation 或 thesis

```text
Author, A. A. (Year). Title of dissertation or thesis [Doctoral dissertation, University Name]. Database or Archive Name. URL
```

### 未出版 dissertation 或 thesis

```text
Author, A. A. (Year). Title of dissertation or thesis [Unpublished doctoral dissertation]. University Name.
```

谨慎使用学位论文；它们通常不应构成 literature review 的主干。

### Film

```text
Director, A. A. (Director). (Year). Title of film [Film]. Production Company.
```

### TV Series

```text
Producer, A. A. (Executive Producer). (Year-Year). Title of series [TV series]. Production Company.
```

### Music

```text
Artist, A. A. (Year). Title of song [Song]. On Title of album. Label.
```

引用乐谱、专辑或演出时调整 media type。

### Webpage

```text
Author or Organization. (Year, Month Day). Title of page. Site Name. URL
```

如果作者与 site name 相同，按 APA 规则可省略 site name。

除非网页是 primary source、官方机构来源、数据页面、政策页面或研究对象本身，否则应谨慎用于学术论文。

### Social Media Profile

```text
Account Name [@username]. (n.d.). Home [Social media page]. Platform Name. Retrieved Month Day, Year, from URL
```

对可能变化的 profile 或 page 使用 retrieval date。

### Social Media Post

```text
Account Name [@username]. (Year, Month Day). First 20 words of post [Description of audiovisuals, if applicable] [Post type]. Platform Name. URL
```

当论文分析 online discourse 或 platform behavior 时，可将 social media 作为 primary material；避免作为学术证据。

## 表格与图

APA-style table：

- 按顺序编号：`Table 1`、`Table 2`。
- table number 放在表格上方。
- 斜体标题放在 table number 下方。
- 必要时在表格下方添加 note，以 `Note.` 开头。
- 解释所有缩写、符号和特殊格式。
- 正文必须引用每个 table。

APA-style figure：

- 按顺序编号：`Figure 1`、`Figure 2`。
- figure number 放在图上方。
- 斜体标题放在 figure number 下方。
- 必要时在图下方添加 note，以 `Note.` 开头。
- 正文必须引用每个 figure。

不要插入装饰性或未解释的表格/图。表格和图必须服务于分析。

## 摘要与关键词

APA-style abstract 通常应：

- 说明问题或目标。
- 说明方法或设计。
- 概括主要发现或预期贡献。
- 说明意义或影响。
- 简洁、自足。

Keywords 应是具体检索词，通常 3-5 个，并在需要时放在 abstract 后。

## APA 6 到 APA 7 的关键变化

需要记住：

- 图书参考文献不写出版社所在地。
- 参考文献条目在使用省略号前最多列出 20 位作者。
- DOI 写成 URL：`https://doi.org/...`。
- DOI 前不写 `DOI:`。
- 三位及以上作者从第一次正文引用起使用 `et al.`。

## 质量检查

最终输出前检查：

1. 每个正文引用是否都有参考文献条目？
2. 每个参考文献条目是否都被正文引用？
3. 作者、年份和拼写是否一致？
4. 文章和章节标题是否使用 sentence case？
5. 期刊标题和卷号格式是否正确？
6. DOI 是否已核实并写成 `https://doi.org/...`？
7. URL 是否真实、稳定且必要？
8. 表格和图是否编号、命名并被讨论？
9. 是否删除了占位 DOI、短链接和示例链接？
10. 无法核查的参考文献是否已删除或标注？
