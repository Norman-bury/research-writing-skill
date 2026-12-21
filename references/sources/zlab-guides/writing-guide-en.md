> Source: https://github.com/zlab-princeton-internal/writing-guide (`README.md`)
> Author: Zhuang Liu / Zhuang Liu Lab @ Princeton University
> License: CC-BY-4.0

# Writing Guide

Zhuang Liu Lab @ Princeton University · By [Zhuang Liu](https://liuzhuang13.github.io/)

[中文版](writing-guide-cn.md)

**Related**: [Figure Guide](figure-guide-en.md)

> This guide was originally intended for our group members. Others are welcome to adopt or adapt it.

Good writing boosts the paper's contributions to the scientific community by making your message clear to readers. It often makes a night-and-day difference in how well the work is understood and used. You have put months of hard work into the project, and it is absolutely worth improving the writing.

This guide was written for humans to read. Writing is itself a way of thinking: deciding what to say and how to say it trains critical thinking and the ability to communicate clearly. I hope the guide helps you become more detail-oriented, appreciate the writing process, and build your own judgment. AI cannot replace human growth in the writing process.

You are welcome to break any rules here; trust your own judgment.

It helps to read through this guide before you start writing, so we can get it right the first time. If you start applying it after you have an initial draft ready, it will take days, not hours.

## **General Principles**

These are the high-level principles of writing. The sections below give more specific rules.

**G.1** **Keep in mind you are writing for the readers, not writing for yourself.** This is the overall guiding principle. You should make the readers comfortable and able to grab what it is as effortlessly as possible. Most of the requirements below are for this purpose. For example, one straightforward corollary:

* **Do not use terminologies or introduce new ones unless *absolutely* necessary.** This makes the readers need to decode what it is every time. Most good papers only have one new term (e.g., Transformer, ResNet).   
        
      


**G.2** **Make it very clear what your most significant contributions are.** Say it very explicitly and concisely, and do not let the readers guess or parse. This should typically be describable in 2-3 sentences. You don't have to do a contribution item list at the end of the intro, though. Discuss it explicitly and in a structured manner in the abstract and introduction. Repeat/paraphrase at other places multiple times.


**G.3** **Tell a story with a conflict.** A good paper reads like a story, and every good story needs a conflict. In the motivation part (abstract and introduction), build up a real tension the reader cannot ignore: an existing approach that falls short in an important way, two goals that seem impossible to satisfy at once, or a widely held belief that the evidence contradicts. Make the reader feel there is no easy way around it and something has to give. Then introduce your work as the resolution. See [ConvNeXt](https://arxiv.org/abs/2201.03545), [DyT](https://arxiv.org/abs/2503.10622), and [Rethinking Pruning](https://arxiv.org/abs/1810.05270) for examples.


**G.4** **Make sure the majority of your experiments are evidence to support the core contributions, not other “interesting” side analysis/phenomenon.** Make sure they are solid enough to convince the readers about your core contributions & findings. Usually, this means various datasets/settings and comparisons with all the essential baselines, all to support the core claims.


**G.5** **Do not overclaim.** We are happy with “smaller” contributions but not with exaggerated claims. When not sure, lean on the rigorous side. This sometimes means adding appropriate conditions to your conclusions.


## **Structure**

**S.1** **Each paragraph should be about a single point, and a reader should be able to summarize each paragraph in one short sentence effortlessly.** If not, split it.


**S.2** Most of your paragraphs should be 5-8 lines long in single-column format, or at most about 14 lines in double-column format (excluding citations). If a paragraph is less than 3 lines, merge it with the other paragraph.


**S.3** Keep the abstract under 18 lines (in single column format); shorter is often better. [This paper](https://arxiv.org/pdf/2403.08632) only has 10 lines. 


**S.4** **Do not put method-level details in the introduction.** The intro should convey the high-level problem, motivation, and contributions. Specifics like which data version you use, which tool you apply, or which hyperparameters you choose belong in the method section. If a reader needs context you haven't introduced yet to understand a phrase in your intro, move it later.


**S.5** Make sure the section/subsection length for the core contribution part (e.g., method, benchmark creation process, or empirical analysis, depending on what your claimed contribution is) has appropriate length and detailed enough. After all, it is your core contributions, unless you would like to emphasize that you did not do much (simplicity).


**S.6** Show failure cases, especially for VLM, VQA, and generation work. Put them in the appendix (or main body if space allows). Failure cases help readers see what the method actually does and where it breaks, which makes the contribution more useful to them.


**S.7** Explicitly discuss the limitations of your work.


**S.8** I recommend placing related work before the conclusion by default, rather than right after the introduction. In most cases this preserves the motivation flow from the introduction directly into the method, without breaking the narrative. Put related work after the introduction only if the reader genuinely needs that background first; usually it can fit into the introduction itself. See [ConvNeXt](https://arxiv.org/abs/2201.03545) for an example with related work at the end.


**S.9** Keep related work short: usually 2-3 solid paragraphs (6-8 lines excluding citations), 4 at most. Start each topic with `\paragraph{}`, not a subsection.


**S.10** **The conclusion must go beyond the abstract.** You can briefly restate the key results, but the conclusion must add implications, interpretation, or forward-looking discussion that the abstract does not contain. A conclusion that merely paraphrases the abstract wastes space and reads as filler. Consider using "Conclusion and Discussion" as the section title. This naturally invites deeper reflection and avoids the trap of a pure summary.


**S.11** Consider short, specific titles for method and analysis sections. Standard titles like "Introduction," "Related Work," and "Experiments" are fine. For method and analysis sections, consider a question or a short description of what you do instead of a generic label, e.g., "What Do Normalization Layers Do?" in [DyT](https://arxiv.org/abs/2503.10622) or "Modernizing a ConvNet: a Roadmap" in [ConvNeXt](https://arxiv.org/abs/2201.03545).


**S.12** Do not use subsubsections, and do not have a section that contains only one subsection. A lone subsection is pointless: either remove the subsection heading and merge the content into the section directly, or add at least one more subsection.


## **Language**

**L.1** **Cut/shorten a word or phrase without losing any meaning, whenever you can, e.g., "xx is a method that does ..." → "xx does ...", or "in order to" → "to".**


**L.2** **Do not use objectively good words to describe your contribution, e.g., novel, critical, great.** This does not boost the readers' perception of the work. You can use words like new, comprehensive, if applicable.


**L.3** **No grammar/spelling error/typo, including captions.** Captions are super important to readers and are subject to many last-minute edits; please don’t forget to check again after editing. Use Grammarly and the checks in [LLM Use](#llm-use) to catch them.


**L.4** Use a mix of long and short sentences. Do not overuse "which", "that", "and", "xxing (e.g., highlighting, demonstrating). You can start a new sentence in such cases.


**L.5** Do not make claims about what is "commonly assumed" or "widely believed" without a citation. Without a citation, readers have no way to check whether the assumption is real. Either cite a source that establishes the assumption, or rephrase to avoid the claim.


**L.6** Avoid clichéd, AI-sounding words, e.g., delve, underscore. Use plain and specific words instead.


**L.7** Use a consistent simple present tense in each section, except maybe for related work, you may choose to use the past tense (but simple present still works).


**L.8** Do not use contraction (isn't =\> is not, don't =\> do not).


**L.9** When an abbreviation appears for the first time, you need to say the full name. Do not assume readers know what it is. Unless it is a one with a citation to a specific previous work.


**L.10** Use "i.e." (that is) and "e.g." (for example) correctly, and do not mix them up. Write them with periods and follow them with a comma, e.g., "e.g., ImageNet".


## **Formatting**

**F.1** **Be consistent in your writing.** 

* Either use italic for "e.g." or not, but pick one throughout the whole paper.   
* Don't use short and long dashes alternatively.  
* Don't use, e.g., "GPT-6" here and "GPT 6" there, or "pre-training" here and "pretraining" there.   


**F.2** Do not have more than a couple of dashes (--- or --) in the paper, unless we absolutely need it. If AI writes any dashes, be sure to remove it.


**F.3** Use bold only where necessary. It is easy to overuse, e.g., bolding whole sentences or several phrases in a paragraph for emphasis. When too much is bold, nothing stands out.


**F.4** Capitalize the first letter only where needed: sentence starts, titles, and proper nouns. Elsewhere, do not capitalize, e.g., after a dash (—), a colon (:), or a list number, and in table headers and figure labels. Too many capital letters look messy.


**F.5** For paragraph titles, we recommend `\renewcommand{\paragraph}[1]{\vspace{1.25mm}\noindent\textbf{#1}}` (from [MAE](https://arxiv.org/abs/2111.06377)) for smoother spacing, and capitalizing only the first word, e.g., "Mask sampling strategy." Keep the format consistent.


**F.6** Use the right precision for results. In almost all cases, 81.23% is not necessary; just do 81.2%.


**F.7** Either use numbers in a math environment (`$82.8$`) or not (`82.8`), but consistently. You may use one style in tables and the other in the main text, as long as each is consistent throughout.


## **Layout**

Handle these last, once the content is final, since earlier edits can shift the layout.

**LA.1** **No widow lines or widow paragraphs.** A widow line is the last line of a paragraph that holds only 1-3 words; shrink the paragraph slightly to remove it. A widow paragraph is one whose last line spills alone onto the next page or column; rewrite to pull it back or push more text forward. `\usepackage{microtype}` can help.


**LA.2** While drafting, do not squeeze content to fit the page limit. Deal with the limit only in the last 24 hours. Until then, keep the paper uncrowded and easy to read.


**LA.3** Make sure each figure/table is at the most easily readable place, considering the position of the text describing it, usually right below the text for the corresponding experiment settings.


**LA.4** Check the spacing around paragraphs after LaTeX's automatic layout. Near the end of a page, or around figures and captions, it can leave a large gap or squeeze things too tightly. Fix these manually, e.g., by moving the figure or adjusting `\vspace`, as long as it does not violate the venue's formatting policy.


## **Figures**

Figures and tables are so important that they deserve their own guide. See the dedicated [Figure & Table Guide](figure-guide-en.md). It covers font, format, visual style, layout, plots, and more.


## **Citations**

**C.1** **Make sure to get all citations precise, i.e., it is relevant to the thing you are saying and also more relevant than the ones you don't cite (i.e., they are relevant and the most relevant).**


**C.2** **Verify every reference.** It must be a real paper with the correct title, authors, and year, and it must be the paper you mean, since two papers can share a method name (e.g., XXGPT). Do not trust LLM-generated bib entries without checking.


**C.3** As a reference point, most of our papers have 60+ references, and papers on mainstream topics often have 90+. Thorough citations give prior work proper credit and help readers see where your contribution fits.


**C.4** Citation density should be healthy, not too many, not too few, not too heavy at certain places, and too light at others.


**C.5** **Make sure to use \\citet and \\citep correctly:**
* **\\citep** = the citation is NOT a sentence component. "...as shown in prior work \\citep{tong2024}" renders as "...as shown in prior work (Tong et al., 2024)"
* **\\citet** = the citation IS a sentence component. "\\citet{tong2024} show that..." renders as "Tong et al. (2024) show that..."
* Simple test: if you remove the citation and the sentence is still grammatically complete, use \\citep. If removing it breaks the sentence, use \\citet.


**C.6** **Follow these rules for reference format** (your `.bib` entries), for a clean, easy-to-read reference list:

* For conferences like CVPR, ICML, only use the 4-letter abbreviation, not the full name.
* Delete the page/volume info, etc, for all entries.
* For conferences we should use @inproceedings, and for arXiv use @article, for the bib entry.
* Check if a paper has a published version. If there is, use it in .bib instead of the arXiv version.
* Get BibTeX entries from Google Scholar (closest to our format), then modify to match the rules above. Avoid arXiv or Semantic Scholar, whose formats are inconsistent.

For anything else you are unsure about regarding formatting, look at [Dataset Bias](https://arxiv.org/pdf/2403.08632) and [MAE](https://arxiv.org/abs/2111.06377) to see what it looks like. MAE covers many cases and has many figures and tables.


**C.7** Do not have duplicate reference entries. This can happen more than we think.


**C.8** Make sure to have a white space between citations and text. It's easy to miss some even if you are aware.


**C.9** Cite in time order if multiple (A et al. 2023; B et al. 2025).


**C.10** Use a soft color for citations (no red, pink, or light green), e.g., the blue used in [MAE](https://arxiv.org/abs/2111.06377):

```latex
\usepackage{xcolor}
\usepackage[pagebackref=false, breaklinks=true, colorlinks,
            citecolor=citecolor, linkcolor=linkcolor, bookmarks=false]{hyperref}
\definecolor{citecolor}{HTML}{0071BC} % citation links
\definecolor{linkcolor}{HTML}{ED1C24} % internal links (refs, TOC, etc.)
```


## **Appendix**

**AP.1** **Apply the same writing and layout standards to the appendix as to the main body.** All rules in this guide (layout, figures, formatting, paragraph structure) apply equally.


**AP.2** **Do not have a page with a single small figure or table and large whitespace.** This happens easily in the appendix, which has many figures and tables but little text, so LaTeX's automatic placement often leaves such pages. Either make the figures and tables fill the page, or adjust the layout manually (e.g., combine figures, add text, or resize).


**AP.3** Consider using `\newpage` at section boundaries to isolate layout impact. Moving one figure in a figure-heavy appendix often cascades into layout problems on subsequent pages. `\newpage` at section breaks prevents this, but do not use it if it would leave the previous page more than half empty.


**AP.4** Check that everything the main text refers to in the appendix (e.g., "see Appendix B") actually exists, and that numbers and names updated in the main text are also updated in the appendix.


**AP.5** Every section/subsection should have some text describing it, not just a table or plot.


**AP.6** Appendix paragraphs should not all be 1–3 lines. Merge related points into substantive paragraphs. They can be shorter than main body paragraphs, but should still be real paragraphs.


**AP.7** If the appendix is long (>5 pages), add a table of contents at the beginning. Use `\minitoc` or a manual list with `\hyperref` links to each appendix section.


**AP.8** I recommend starting the appendix with `\section*{\Large Appendix}` and calling it "Appendix" rather than "supplementary materials".


## **Project Setup**

**P.1** **I recommend syncing your Overleaf project with Dropbox (and using the Dropbox desktop app).** Figures you save locally then appear in Overleaf automatically, with no manual uploading. It also gives you a backup if Overleaf goes down.


**P.2** I recommend using a single .tex file named `main.tex` (not abstract.tex, intro.tex, etc.). It makes searching and navigating the whole paper much easier. Even a very long or complex table is better kept in the main file.


**P.3** Use latex commands for the method name and shortened method name, as they may need to be changed later, e.g., `\newcommand{\method}{MethodName\xspace}` (with `\usepackage{xspace}`, so a space follows automatically).


**P.4** Remove outdated files (old figures, unused `.tex` and `.bib` files, previous versions such as `paper_v2.tex` or `submission_icml.tex`, `rebuttal.tex`, etc.) from the Overleaf project, so collaborators do not get confused or accidentally edit an old file. Back up locally first if needed.


**P.5** Install Grammarly extension on web browser and make sure it is working in checking grammar/spelling on Overleaf.


## **LLM Use**

**LLM.1** **I recommend not letting LLMs or coding agents (e.g., Claude Code, Codex) edit your text directly.** Ask for suggestions instead, e.g., "Please propose revision suggestions minimally/only when very necessary", and use your own judgement on which ones to take.


**LLM.2** Before submitting, check the venue's policy on LLM use. Policies differ across venues and even tracks, and some require you to disclose how LLMs were used in writing the paper.


**LLM.3** Use a coding agent to check the whole paper project. Open a coding agent (e.g., Claude Code, Codex) in your paper's project folder and let it check the paper. It can read the .tex source and the PDF together, and catch grammar errors, typos, inconsistencies, and violations of this guide item by item.


**LLM.4** Run the check with more than one strong model or agent, and run it more than once (in a new session each time). Each run tends to find new problems.


## **Submission**

**SUB.1** For conference submissions, make the main text exactly fill the page limit, not one line less, not one line more. arXiv versions do not need to.


**SUB.2** Keep the abstract on OpenReview and arXiv in sync with the final PDF, which often changes at the last minute. Remove LaTeX commands (e.g., \\citet{}, \\emph{}, \\methodname{}), and check that math symbols and links display properly.


**SUB.3** Remove all author comments from the PDF (a switch like `\commentsfalse` in [Useful LaTeX commands](#useful-latex-commands) hides them at once), and all LaTeX comments and unused files from the source. The full LaTeX source is public once the paper is on arXiv.


**SUB.4** Once the paper is accepted, note the venue in the arXiv comments field.


## **Code Release**

**CR.1** Include commands in the main readme for the most important code to run.


**CR.2** Include paper title, institutions, authors, arxiv links, license, acknowledgement, and bib citations. Add the conference details after acceptance.


**CR.3** Make the links in the paper (e.g., to the code repo or project page) clickable, and use proper markdown in the README.


**CR.4** Use a coding agent (e.g., Claude Code, Codex) to improve code file organization & naming, repo naming, and README structure.


## **Dissemination**

This is very important. Increasingly, people read materials other than the paper itself. When your paper goes public (arXiv release / acceptance), prepare the following to help the work reach people. The goal is to help good work reach the people who need it. Do not hype it: hyping goes against our general principle (G.1) that writing is for the benefit of readers.

**D.1** GitHub code release. Release code and models. See the Code Release section above.

**D.2** Twitter/X thread. Draft a thread in [Typefully](https://typefully.com/). The first tweet can show a key figure, a demo, or a paper screenshot (e.g., the first page).

**D.3** LinkedIn or other social media. Consider also posting about the work on LinkedIn or other social media.

**D.4** Project website or blog. Make a project website, a blog post, or both. If you only do one, a blog is usually the better choice. A blog can also share the story behind the work and your personal experience doing it.

**D.5** Presentation video. Make a short (~5 min) slides presentation recorded with PowerPoint and upload it to YouTube. This is broadly applicable to most papers. Optionally, also make a short video, ideally showing a real demo of the work. This suits some kinds of work more than others.

**D.6** Talks. Accept invited talks, and proactively get yourself invited to seminars, reading groups, and other venues to present the work.


## **Useful LaTeX commands**

```latex
% Finer spacing, which can remove some widow lines
\usepackage{microtype}

% Method name (\xspace adds the following space automatically)
\usepackage{xspace}
\newcommand{\method}{MethodName\xspace}

% Citation and link colors
\usepackage{xcolor}
\usepackage[pagebackref=false, breaklinks=true, colorlinks,
            citecolor=citecolor, linkcolor=linkcolor, bookmarks=false]{hyperref}
\definecolor{citecolor}{HTML}{0071BC} % citation links
\definecolor{linkcolor}{HTML}{ED1C24} % internal links (refs, TOC, etc.)

% URL line breaks
\usepackage{url}
\def\UrlBreaks{\do\/\do-}

% Paragraph titles: bold, inline, with a small space before
\renewcommand{\paragraph}[1]{\vspace{1.25mm}\noindent\textbf{#1}}

% Author comments; change \commentstrue to \commentsfalse to hide all of them
\newif\ifcomments \commentstrue
\newcommand{\ab}[1]{\ifcomments{\color{orange}[AB: #1]}\fi}
```

---


## Acknowledgements

Many points in this guide are inspired by, or directly taken from, the following resources. I thank the authors for sharing them, and highly recommend reading them in full.

- Simon Peyton Jones, [How to Write a Great Research Paper](https://www.microsoft.com/en-us/research/academic-program/write-great-research-paper/)
- Bill Freeman, How to Write a Good CVPR Submission ([slides](https://billf.mit.edu/wp-content/uploads/2014/02/cvprPapers.pdf), [talk at CVPR 2018](https://youtu.be/MKUCz_3Ee0A?t=288))
- Jitendra Malik, How to Write a Good Paper ([slides](https://deviparikh.com/citizenofcvpr/static/slides/malik_write_good_paper.pdf), [talk at CVPR 2018](https://www.youtube.com/watch?v=imEtTnQKt4M))
- Jia-Bin Huang, [Research 101: Paper Writing with LaTeX](https://www.slideshare.net/slideshow/research-101-paper-writing-with-latex/72377683)
- Andrej Karpathy, [A Survival Guide to a PhD](http://karpathy.github.io/2016/09/07/phd/)

---


## TODO

- **Add more examples**: Add bad/good examples for more rules (collapsible).
- **Dissemination examples**: Add good examples for the Dissemination section (D.*), especially a good blog post, a good Twitter/X thread, and a good project website. Once mature, consider splitting Dissemination into its own document.
