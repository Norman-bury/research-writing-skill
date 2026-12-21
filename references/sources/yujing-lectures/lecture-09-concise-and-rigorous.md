# 第九讲：英文学术论文之英文规范——如何做到简洁与严谨

- **讲次**：第九讲
- **中文标题**：英文学术论文之英文规范——如何做到简洁与严谨
- **英文标题**：English Standards for Academic Papers — How to Be Concise and Rigorous
- **主讲人**：于静，副研究员，中国科学院信息工程研究所
- **视频链接 / BV号**：[BV1aa411n7Ys](https://www.bilibili.com/video/BV1aa411n7Ys/)
- **时长**：26:43
- **官方课件**：[static/9.pdf](https://mmlab-iie.github.io/course/static/9.pdf)（共 9 页）
- **课程主页**：https://mmlab-iie.github.io/course/
- **转录来源**：已有完整课堂逐字稿精校

---

## 幻灯片结构与图表说明

> 以下依据官方课件 9 页结构与图示内容整理，全部图示均以文字、列表和表格形式呈现。

### Slide 1：封面

- 科研与英文学术论文写作
- 第九讲 英文学术论文之英文规范——如何做到简洁与严谨
- 于静 副研究员，中国科学院信息工程研究所
- 课程主页：https://mmlab-iie.github.io/course/
- 2022.07 @ Bilibili

### Slide 2：英语写作规范——八项注意

课件用红、绿两类括号区分难易程度：

- **较难（红色括号，涉及英文思维方式，本讲重点）**：
  1. 精简的表达方式
  2. 严谨的叙述逻辑
- **相对容易（绿色括号，有固定规则与检查清单，第十讲重点）**：
  3. 专业的学术用语
  4. 规范的符号使用
  5. 标准的学术术语
  6. 客观的图表绘制
  7. 正确的文献引用
  8. 坚守的学术道德

### Slide 3：英语写作规范（1）——精简的表达方式

- **开篇引用施一公**：
  > 论文只是一个载体，是为了向同行们宣告你的科研发现，是科学领域交流的重要工具。所以，在科研论文写作时，一定要谨记于心的就是：用最简单的话表达最明白的意思！
- **案例对比（ET-BERT Introduction 段落）**：
  - **左侧：最初版本（学生初稿）**
    - 标注问题：**“表达：一句话 3 个从句 | 问题：混淆方法和问题，无重点！有语病！”**
      > *Motivated by the above idea, we propose a novel framework for classifying encrypted traffic in this paper, encrypted datagram representation by pre-training (ET-BERT), for learning generic features in large-scale unlabeled encrypted traffic (Figure 1(c)).*
    - 标注问题：**“表达：一句话 44 个单词 | 问题：加入太多细节，无重点！有语病！”**
      > *We define a special structure, BURST, to depict a traffic flow and represent it with the bi-gram language model for highlighting the structural features of the traffic transmission. To learn application-specific generic features, the proposed framework consists of a two-part model: pre-training and fine-tuning. Specifically, the high-dimensional representations of dependencies that bridges the gap between different datagram bytes are provided by pre-training in large-scale unlabeled encrypted traffic, and the generic representations of specific encryption scenarios are supported in fine-tuning with small labeled traffic through reusing the pre-training results.*
  - **右侧：最终版本（camera-ready）**
    - 层次拆解标注：**一句话命名方法及问题 | 一句话突出方法目标 | 一句话介绍方法创新 | 一句话表达核心方法思路**
      > *In this paper, we propose a novel pre-training model for classifying encrypted traffic, called Encrypted Traffic Bidirectional Encoder Representations from Transformer (ET-BERT). It aims to learn generic traffic representations from large-scale unlabeled encrypted traffic (Figure 1(d)).*
      >
      > *We first propose a raw traffic representation for pre-training. Each traffic flow is presented by a transmission-guided structure, denoted as BURST, which serves as the input. The proposed framework consists of two stages: pre-training and fine-tuning. Specifically, the pre-training network with Transformer structure obtains datagram-level generic traffic representations by self-supervised learning on large-scale unlabeled encrypted traffic.*
      （终稿后续紧接两项核心任务 `Masked BURST Model (MBM)`、`Same-origin BURST Prediction (SBP)` 与少标注微调过程的简要概括。）
- **底部三条 Tips**：
  1. 一句话只表达一个意思！
  2. 减少中文翻译英文！
  3. 避免重复表达！

### Slide 4：英语写作规范（2）——严谨的叙述逻辑（审稿人读不懂的瞬间）

- **情境设定**：“假设审稿人还有一个小时审稿 deadline，刚打开你的论文，读到……”
- **三类“读不懂”的反例**（每类右侧配“疑惑问号”表情）：
  1. **一句话**：`Now, we could use CoTNet model to predict the result of that dataset.`（`CoTNet` 从未定义，不知来源与用途）
  2. **一个公式**：`α_i = softmax(w_a^T tanh(W_1 v_i + W_2 q))`（红框圈出 `w_a^T`、`W_1 v_i`、`W_2 q`，符号均未定义）
  3. **一个图**：展示含 `question`、`object feature`、`weight summing`、`Cross Modal attention`、`Pretrain model`、`relation`、`answer` 等未解释模块与粗糙连线的框架图（红框圈出关键模块，输入/输出/创新不明）

### Slide 5：严谨的叙述逻辑——Tip (1) 在术语使用前定义解释！

- 示范论文：`3. Our Approach`（CoTNet 论文节选），高亮句：
  > *Next, a novel Transformer-style building block, named Contextual Transformer (CoT), is introduced for image representation learning.*
  > *...two kinds of Contextual Transformer Networks, i.e., CoTNet and CoTNeXt deriving from ResNet [22] and ResNeXt [53], respectively, are further elaborated.*
- 要点：首次出现即说明模块类型、全称、缩写、来源及用途，回答了 Slide 4 中 `CoTNet` 的疑问。

### Slide 6：严谨的叙述逻辑——Tip (2) 给出公式后集中对定义及公式中的符号进行解释

- 示范论文公式与紧随其后的 `where ...` 集中解释：
  - 公式 (1)：`α_i = softmax(w_a^T tanh(W_1 v_i + W_2 q))` → `where W_1, W_2 and w_a (as well as W_3, ..., W_12, w_b, w_c mentioned below) are learned parameters. q is question embedding encoded by the last hidden state of LSTM.`
  - 公式 (2)：`β_ji = softmax(w_b^T tanh(W_3 v'_j + W_4 q'))` → `where v'_j = W_5[v_j; r_ji], q' = W_6[v_i; q] and [·;·] denotes concatenation operation.`
  - 公式 (11)–(12)：`m_j^(t+1) = W_11[m_j^(t), c_j^nei, h^(t)]`，`c_j^nei = Σ_{k∈N_j} W_12[m_k^(t), r_jk]` → `where N_j represents a set of 1-hop neighboring nodes regarding the memory entity m_j and c_j^nei is the contextual memory representation. Then the updated memory is served as the new knowledge memory used in the next reasoning step.`

### Slide 7：严谨的叙述逻辑——Tip (3) 有清晰的段落结构，段落/章节之间有过渡！

- 示范论文：*Mucko*（Fact-based VQA, IJCAI 2020）摘要与引言全文，配模型动机示意图（输入图像、dense captions、问题 *"What is the red cylinder object in the image is used for?"*、fact graph、semantic graph、cross-modal knowledge reasoning、答案 *"firefighting"*）。
- 页面右侧提炼的典型过渡逻辑链条：
  - 为了缓解上述问题，\*\*\*提出……
  - 然而，他们方法只……
  - 但事实上，需要……
  - 本工作中，我们提出……
  - 具体来说，我们首先……
  - 在上面构建的表征基础上，我们进行……
  - 然后，实现……

### Slide 8：严谨的叙述逻辑——Tip (4) 图表文字清晰直接表达内容，与图注、表注、正文一致！

- 示范论文：*Mucko* 的 **Figure 2**、**Table 1** 与 **Table 2** 并列展示：
  - **Figure 2**：`Multi-modal Heterogeneous Graph Construction` 与 `Cross-modal Heterogeneous Graph Reasoning` 两大模块（输入图像与问题 → DenseCap 描述 → Fact Retrieval 候选事实 `<Fire hydrant, UsedFor, Firefighting>` 等 → 构建 visual/fact/semantic 异构图 → 模态内与跨模态推理 → 输出答案）。
  - **Table 1（FVQA 数据集 SOTA 对比）**：

| Method | Overall Accuracy top-1 | Overall Accuracy top-3 |
| --- | ---: | ---: |
| LSTM-Question+Image+Pre-VQA | 24.98 | 40.40 |
| Hie-Question+Image+Pre-VQA | 43.14 | 59.44 |
| FVQA (top-3-QQmapping) | 56.91 | 64.65 |
| FVQA (Ensemble) | 58.76 | - |
| Straight to the Facts (STTF) | 62.20 | 75.60 |
| Reading Comprehension | 62.96 | 70.08 |
| Out of the Box (OB) | 69.35 | 80.25 |
| Human | 77.99 | - |
| **Mucko** | **73.06** | **85.94** |

  - **Table 2（Mucko 关键组件消融实验）**：

| Method | Overall Accuracy top-1 | Overall Accuracy top-3 |
| --- | ---: | ---: |
| Mucko (full model) | 73.06 | 85.94 |
| w/o Semantic Graph | 71.28 | 82.76 |
| w/o Visual Graph | 69.12 | 78.05 |
| w/o Semantic Graph & Visual Graph | 20.43 | 29.10 |
| S-to-F Concat. | 67.82 | 76.65 |
| V-to-F Concat. | 69.93 | 80.12 |
| V-to-F Concat. & S-to-F Concat. | 70.68 | 82.04 |
| w/o relationships | 72.10 | 83.75 |

- 核心要求：图内文字、图注、表注与正文中的模型名、模块名、变量名和指标名必须严格一致。

### Slide 9：结束页

- 欢迎大家在 B 站留言交流！
- 于静 | 邮箱：yujing02@iie.ac.cn
- 课程主页：https://mmlab-iie.github.io/course/
- 研究组主页：https://mmlab-iie.github.io/
- 知乎专栏：https://www.zhihu.com/column/c_1284803871596797952

---

## 完整精校课堂讲授转录（去气口精华版）

### 一、开场：英文写作难在逻辑思维，而非只是“不是 native speaker”

各位同学，大家晚上好。今天我们进入下一个讲解的内容——英文学术论文的英文规范问题。很多同学都给我提出很多问题：我不是英文的 native speaker，怎么样把我的英文学术论文写得既地道又专业？所以很多时候大家觉得自己英文写作不好是因为英文不好。但今天我想通过跟大家分享一些英文学术论文里面的英文规范，其实想告诉大家，现在大部分同学的问题并不是出在表达语言本身，而在于你英文的逻辑思维问题。

所以今天这一讲，我觉得对大家应该非常有帮助。一方面，关于怎样用英文的思维去写学术论文，我会给大家提出一些很实操的建议；另外，我还会给大家提供很多工具，包括怎么样规范自己的英文专业术语、符号定义、英文拼写检查等等，把这些比较实操实用的小工具也分享给大家。

### 二、英语写作规范的“八项注意”

英文写作规范其实非常繁琐，涉及非常多细节，大家的问题都是五花八门的。我大概把最核心、大家常犯的一些问题总结成了“八项注意”：标红和标绿的两大块。我觉得最难的，其实是涉及大家英文思维方式的内容——包括怎么样做精简的表达、怎么做严谨的叙述，这个我觉得是最难的。但大家常问的问题往往不在于表达层面，反而在于下面这些很细节的方面，包括怎么用专业术语、怎么把符号定义清楚。下面的这些往往更容易一些，所以我会花上下两讲去介绍这八项内容；前一讲我会重点展开，拿具体的例子讲怎么样表达更精简、更严谨。

### 三、规范（1）精简的表达方式：施一公名言与 ET-BERT 实例修改

其实施一公老师曾经说过一个特别关键的观点，道出了英文学术论文写作的核心目标：我们要用论文去告诉你的同行你发现了什么。论文只是一个载体，是为了向同行们宣告你的科研发现，是科学领域交流的重要工具；就是用大家有共识的学科领域的语言去做成果交流，而不在于你把这个东西描述得多高大上、多五花八门。所以最核心的是，你怎么用最简单的语言把你最直接、最明确的成果表达出来。这就是我们做科研学术论文写作的目标。

下面我想拿一个学生的具体例子给大家看看：大家在第一版或者最初写论文的时候，那种思维方式到底和我们最后定稿的、真正让同行能够理解的思维方式有多大的差距。

我们先看一下最左边的最初版本，这里标出颜色的几句话作为典型例子展开讲一下。这段话出现在我们论文 Introduction 的最后面——大概发现了问题之后，再讲针对问题我这篇论文想提出什么方法。大家的思路都比较类似：提完问题之后接着说“我提了一个大概什么样的思路，重点解决了什么样的问题”。

#### 初稿第一句：一句话塞入三个意思

大家来看他第一句话一开始是怎么写的：“基于上面这些启发和想法，我们提出了一个新的框架用来做加密流量分类，做加密数据报文表示的预训练，模型名字括号括起来叫 ET-BERT，用来在大规模无标注的流量数据上学习通用特征。”

首先，这句话非常长。大家一开始写英文的时候，习惯于把自己中文的逻辑顺畅写清楚——若干个逗号连接的句子——然后习惯性地放在英文翻译软件里，让它自动翻译成若干个从句；也可能是完全依据中文的表达逻辑一句一句直译成英文，觉得这些表达就应该放在一个句子里面，所以中间加了很多逗号。但大家读的时候会发现，首先加了这么多逗号不符合英文语法，这是最关键的。第二，一旦不符合语法，这个句子里包含的很多个意思就都说不清楚了。大家可以分析一下这句话里包含的三个意思：

1. 他想表达自己提出的模型名字叫什么（ET-BERT）；
2. 他想表达模型技术上的创新是什么（用预训练得到了什么样的表示）；
3. 他想表达做了这个技术之后想实现的目的或解决的问题是什么（在这种无标注数据上得到通用表示，对无标注数据做分类）。

这些信息我们都希望在这一段里表达清楚，但当你把所有信息量汇聚在一句话里表达时，每一个想突出的意思都没有表达清楚。

#### 终稿改写：拆分命名、目标与创新

我们看一下最后改的 camera-ready 版本是怎么重新组织这些表达内容的。首先第一句话很明确地只表达一个意思：“这篇文章提出了一个预训练模型，用来做流量分类”——这肯定是它的 contribution，先说清楚你做的技术创新和你解决的问题（这也呼应了我们当时讲题目时说要怎么组织题目）。

接着他明确说了这个模型叫什么。这一点其实特别重要：如果你在论文里给模型起了一个明确的名字，不管你怎么命名的，都要给它一个明确的说法——是用单词首字母缩写的，还是做了明确的含义界定，在这里说清楚，后面所有用到这个名字的地方就不用再解释了。最初版本并没有把这个名字的由来说明白；而在 camera-ready 里，他解释了这个名字的意思：Encrypted Traffic Bidirectional Encoder Representations from Transformer（ET-BERT），很清晰——名字本身就代表了它的创新性和解决的问题，括号里再给出缩写。所以这一句话只说明了一件事：我提出的模型叫什么、它解决了什么问题。

第二句话，改进版本把最终这个模型能够达到的目标单独用一句话表述清楚。大家回想一下我们之前讲 Abstract 怎么写的时候，也是要先用一句话很清晰地把你做的这件事的思路讲清楚。你看他这样写：*“It aims to learn generic traffic representations from large-scale unlabeled encrypted traffic.”* 就是为了从大规模、无监督、没有标注的数据里学通用表示。这其实就是它最核心的创新地方，也是在 motivation 图里和现有方法最大的区别。

大家特别习惯在这一段上来就讲第一步怎么做、第二步怎么做、第三步怎么做。其实你加了这句引领的话，就会预告读者：“我下面就要讲我怎么样实现在无监督数据里面学习通用表征；为了达到这个目标，我后面第一步、第二步、第三步怎么做的。”所以我特别想跟大家说一个核心点：**你一篇论文里的任何一句话都是有目标的**，不是我想把所有我知道的东西都表达出来，而是任何一句话不管是引领下文还是引导读者，都一定要传输出你核心想让他有印象的最重要的信息。而且这些信息一定是有结论、有数据和有分析支撑，然后再有最后结果的。这一段话也是一样的逻辑：我提出了一个东西，这个模型是要达到这样的目标；下面蓝色的这些话，就是我第一步怎么做、第二步怎么做、第三步怎么做，环环相扣地告诉他我怎么解决这个目标。

#### 初稿 44 词长句 vs. 终稿核心思路概括

再看下面最初版本里学生讲自己方法的那句话。我为什么重点标出来？因为大家也很习惯一句话一逗到底，我数了一下，这句话有 44 个单词。大家可以自己暂停看一下它具体写的内容。这里面他其实把很多模型细节——数据从原始数据到最后模型输入中间做了哪些详细的变换、数据怎么流转、怎么支撑到下游任务等等——都加进去了，反而冲淡了整个大流程的介绍。也就是说，一句话非常长的时候，别人不知道你重点想表达什么，也就无法通过一个逻辑清晰、有层次的表述去呼应前面那句绿色“目标”的话。在审稿人看来，就会在脑海里产生“那我这样做也可以，为什么不那样做”的负面印象。

你看终稿其实特别简单：先用一句话把核心的方法总结出来。左边那么长的 44 个单词，核心方法其实就是他提出了一个结构（BURST），把这个结构应用在原始数据上，让它得到了一个能输入给预训练模型的表示。至于这个结构具体怎么样去处理、怎么得到，在方法部分还会详细讲；在 Introduction 里讲的时候，重点要讲逻辑：我先提了一个什么样的表示（这是一个很重要的环节）；基于这个表示，接着又提了一个预训练和微调的框架；然后再讲预训练的框架是什么样的、微调的过程是什么样的。重点讲清楚你三块创新里每一块核心的东西是什么，而不需要在这里展开讲这些核心的东西具体怎么实现。

#### 精简表达的三个 Tips

所以我觉得只要记住这三个 Tips，就能很大程度上避免句子特别冗长又没有重点：

1. **一句话只表达一个意思。** 就像我做 PPT 一样，每一页 PPT 其实只表达一个意思——不管我有大量的结论、有数据支撑，还是有建议，这一页 PPT 就只表达一个意思。你的句子也是一样的：我可以用各种数据、名字缩写等方式去辅助表达，但只表达一个核心意思。
2. **尽量避免直接中文翻译英文。** 不管是刚入门还是后面熟悉之后，都尽量避免先写成中文再找翻译软件翻译成英文，或者自己从中文直译成英文。大家要习惯用英文的逻辑和常用的表达去写英文论文。看现有英文论文的时候，也一定记得不要上来就丢进翻译软件里翻译，因为作者最核心的一些想法和细节上的创新，就蕴含在非常精巧的一两个关键词表达上；翻译软件翻译出来之后，你是看不出这些细微差别的。真正想了解一个作者的核心想法和创新时，一定要仔细琢磨他为什么这么表达；当你真正理解之后，他的表达方式和思维方式就可以借鉴过来，灵活运用到你的论文里。
3. **避免重复表达。** 大家一开始写作的时候，因为习惯于只从一个维度去突出工作重要的地方，不管在 Introduction、Abstract 还是方法里面，总是翻来覆去就讲这么一句话。避免重复的一个很大方法，是更深入地问自己：这个方法到底对领域有什么重要的作用？为什么有这样的作用？我可以通过什么样的公式证明它能够达到这样的作用？以及我通过什么样的实验结果证明它确实做到了？这样你在论文的不同地方，就会从不同角度去同时印证相同的结论——通过事实也好、理论或公式分析也好、对现有方法的分析也好——去支撑这个结论。所以在不同地方说出的话一定是不一样的，而不是干巴巴地反复说“我能做到”，那样基本上是不能说服别人的。

### 四、规范（2）严谨的叙述逻辑：审稿人读不懂的三种典型场景

下面一个很大的问题是，很多表达给审稿人造成了很大的阅读障碍，很难在短时间内充分理解你的论文。一般审稿人很多时候都会在 deadline 之前才打开你的论文，在一两个小时之内快速看一遍，然后给你一个判断。这个时候，如果你有逻辑不清晰或者定义没表达清楚的地方，审稿人是没有耐心和时间像你一样去思考它背后到底是什么逻辑的——他就是读不懂；读不懂，就是你没有表达清楚。

“读不懂”有很多种原因：

1. **突然冒出未定义的模型或术语。** 比如审稿人突然看到一句话：“我们能用什么 `CoTNet model` 去做某件事情”，但前后左右从来没见过这个 model 的名字出现在哪里，它到底代表什么意思？那审稿人从这个时候往后其实就很难再读懂你后面的东西了，会觉得这是一个很关键的东西但完全不知道是什么意思。
2. **随时自定义新符号且缺乏定义解释。** 很多同学写到哪里就随时定义一个新的符号。一方面它可能和当前领域里大家共识的符号定义不一致；另一方面即使大家都默认这个符号表达什么意思，但在符号出现之后你依然没有给它明确的定义解释——不管它代表什么，如果它是一个变量，又是怎么计算得到的——审稿人依然存疑，难以继续清晰理解。
3. **关键图表中信息不清。** 论文里最一目了然的就是你的图。如果之前我们讲的方法框架图里，关键信息、定义逻辑和创新性都没有表达清楚，审稿人在还没细读论文之前先看这几个关键图时，没法快速理解你的核心内容，再回头看论文就会浪费大量时间。

所以不管是语言、公式还是图片，一篇 A 类论文在每一个环节上，都需要让审稿人最快捷、最清晰、最准确地理解。

### 五、严谨叙述的四条具体建议

#### Tip 1：在术语使用前先定义解释

不管是模型名字、变量名字，还是任何第一次出现的专业术语，一定要提前定义清楚。如果有缩写的话，把它的全称和缩写同时出现在第一次定义的位置（比如示范论文里先引出 *Contextual Transformer (CoT)*，再说明由此派生的 *CoTNet* 与 *CoTNeXt*），那后面大家就不用再反复提及了。

#### Tip 2：公式后集中解释符号（三层递进）

我最近给学生改论文非常头疼的就是，改了很多版，他依然没法把论文里所有公式的符号定义清楚，给审稿人的感觉就是很凌乱、没有体系、没有那种 step by step 的思路。这里我提三点层层递进的建议，每一个都要做到：

1. **遵守通用的数学符号规范。** 学术论文里数学符号怎么定义——标量用什么符号，变量、向量、矩阵哪些是斜体、哪些是正体、哪些加粗、哪些不加粗、哪些大写、哪些小写——这些其实都有统一规范。如果和大家的认知相违背，会给阅读造成特别大的障碍。（后面一讲我也会给大家介绍总结好的规范手册。）
2. **遵守小领域内约定俗成的符号共识。** 有时候大家知道了通用规范，但忽视了自己小领域里（比如计算机视觉）图像、文本分别习惯用什么符号定义。大家图像都习惯用大写 `I`（image），而你对图像偏偏用大写 `T`——逻辑上虽然没有问题，但大家默认 `T` 代表 `text`（文本）。这样就和大家认知冲突了，即使你最初提及时给出了解释，但后面公式反复出现或者不断更新特征表示时，同样用 `T`，审稿人可能已经不记得你最初的定义，就会产生很大误解：“文本为什么要像图像一样处理？”当你用领域内约定俗成的共识语言表达时，就省去了很多不必要的歧义。
3. **文章中出现的每一个变量都要显式定义解释。** 即使符号本身是规范的、也是大家常用的，只要在你文章里出现，就要像范例里那样，在每一个公式后面详细展开每个变量是什么含义。

#### Tip 3：清晰的段落结构与过渡词

大家经常写文章时为什么会出现“前言不搭后语”？明明写了很多东西、提供了很多信息，但别人看完之后大脑没有任何印象——那就是你论文里没有写出一个完整的 story。

我觉得要写出完整 story 有一个小 trick：**写文章的时候一定要告诉自己用过渡词。** 过渡词既是告诉审稿人，也是告诉自己：“我当前说这句话跟前面是什么关系？跟后面一句话有什么关系？”这样你就会不断追问自己，有意识地把所有信息有因果、有逻辑地表达出来。

比如在 Introduction 里面：这个任务有这样的问题 → 为了缓解上述问题，现有方法提出了哪些解决方案 → 然而这些方案还是存在很多问题，只能做到某种程度的解决 → 但事实上要真正解决这个问题还需要做到什么 → 所以本工作提出了什么方法 → 具体来说，我们先怎么样 → 在此基础上又进行了什么操作 → 然后实现了什么。当你把零散的句子先排列出来，再在中间加上衔接语言，你甚至会重新改写之前那些干巴巴的客观事实，让它们更好地支撑你前面提出的思路。无论段落之间还是一段里的句子之间，都要加上过渡词去强化自己的逻辑思考，也让审稿人有逻辑地读懂你的论文。

#### Tip 4：检查图、图注、表注与正文的完全一致性

定稿最后 check 论文的时候，一定要仔细检查：图里的符号定义和模型名字定义、正文里面、图注和表注（caption）里面，以及所有实验结果图表中出现的文字和名称，必须保持完全一致。

我的学生初期不太相信这些，忽视了检查实验结果分析里和正文分析里的名字是否和一开始对应，导致审稿人直接说：“你这个图的结果和这个表表达的东西都不是一个模型，你用的是什么模型？”最后 rebuttal 的时候，当然可以说“我们写错了”，但这会给审稿人一个特别不专业、不认真的科研态度印象，他同样会质疑你其他的东西。所以定稿前务必把所有图注、表注、正文、图片里表达相同东西的地方全部核对一致。

好，这一讲就简单给大家介绍到这儿。后面还有具体的很多实操小工具给大家提高效率。谢谢大家。
