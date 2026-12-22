---
name: literature-synthesis
description: Use when searching, verifying, digesting, or synthesizing academic literature for Introductions, Related Work, or standalone Survey papers - enforces verified citations and mechanism-axis synthesis without boilerplate
allowed-tools: Read Write Edit Bash WebSearch WebFetch
---

# 文献检索、验真与机制轴综合（Literature Synthesis）

本技能统一负责文献检索、真实性核验、本地资料消化与引言/研究现状/独立综述写作。核心铁律：**绝不编造文献或 DOI；优先使用本地知识库已核验文献；按机制轴对比综合，杜绝逐篇罗列报菜名与套话模板。**

## 1. 本地库优先与多源检索验真

1. **优先消化本地文献库**：写作前先用 `python3 scripts/rw.py audit-kb <PROJECT>` 盘点本地 PDF、笔记与题录文件，配合 `python3 scripts/rw.py digest <pdf/docx>` 提取关键内容并登记至 `<PROJECT>/.paper/refs.json`（兼容纯字符串与 `{"bib": "...", "source": "..."}` 对象格式）。
2. **英文文献检索与三源核验**：需要补充英文文献时，优先调用自带检索与核验脚本，严禁凭记忆拼凑文献信息：
   ```bash
   python3 scripts/scholar_search.py "<query>" --sources crossref,semanticscholar,arxiv --year 2021-2026 --format json -o candidates.json
   python3 scripts/rw.py verify-refs candidates.json --out .paper/verified_refs.json
   ```
   （无外网环境可加 `--offline` 仅做结构校验，绝不伪造已联网核验状态。）
3. **中文文献检索协作**：AI 无法直连知网/万方/维普，提供精准中英文检索式、核心期刊筛选建议与关键词组合，由用户检索导入后共同整理入库。

## 2. 机制轴综合写作协议（反逐篇罗列）

配合 `references/craft/intro-axes.md` 与示例 `skills/literature-synthesis/references/gpr-introduction-example.md`（仅借鉴论证结构，绝不照搬领域内容）：

1. **按机制/理论轴组织，不按作者流水账**：
   - 从本文核心问题反推出 **2—4 条正交机制轴**（如背景建模、局部/全局表示、因果识别路径、规范解释路径）；
   - 先讲清前人路线的核心假设与适用条件，再明确指出其在本文场景下的局限，自然导向本文方法或研究问题。
2. **精选核心文献深评 + 同类归簇**：
   - 每条机制轴挑选关键代表作拆清方法机理与失效边界，其余同类工作按共性合并归簇挂引，避免每篇文献机械开一句“X 提出了……；Y 研究了……”。
3. **严禁空洞套话模板**：
   - 禁止“……是近年来……研究的热点之一”“尽管已有研究取得了显著进展，但在……方面仍存在不足”等空壳句式，也禁止无出处泛指“大量研究表明……”；
   - 独立综述体裁（`genre: review`）同时读取 `genres/review.md`，补充检索策略透明性、分类维度与未来开放问题矩阵。

## 3. 引文稳定键与规范冻结

- 顺序编码制（`gbt7714_numeric` / `ieee_numeric`）起草期统一用 `[@key]` 对应 `.paper/refs.json`，全稿定稿由 `python3 scripts/cite_number.py`（或 `python3 scripts/rw.py cite`）按首次出现顺序冻结编号并生成参考文献表；
- 作者-年份制（`apa7` / `author_year` / `mla9`）与脚注制（`footnote` / `chicago18`）按 `tracks/{zh,en}/` 与 `disciplines/` 对应规范执行。
