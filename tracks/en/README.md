# English Academic Track（英文论文轨道）

This track governs English manuscripts across all genres (journal/conference papers, theses, standalone surveys, proposals) and all five disciplines.

## 1. Trigger & Language Decoupling
- Enter this track whenever the user asks for an English paper/section/polish, targets an English venue (SCI / SSCI / IEEE / ACM / Nature / Springer / Elsevier / ACL / NeurIPS / CVPR / ICLR / Lancet / etc.), or requests Chinese-to-English academic reconstruction.
- **User chat language ≠ manuscript language**: the user may discuss in Chinese while the target manuscript stays in publication-ready academic English.

## 2. Citation Style Matrix (Frozen in `.paper/meta.json` `citation_style`)
| `citation_style` | Typical Disciplines / Venues | Guide |
| :--- | :--- | :--- |
| `ieee_numeric` | STEM, CS, Engineering, Earth Science, IEEE / Springer / Nature / Elsevier / ACM numeric venues | [ieee-numeric-format-guide.md](citations/ieee-numeric-format-guide.md) |
| `apa7` | Empirical social sciences, psychology, education, management, linguistics | [apa7-format-guide.md](citations/apa7-format-guide.md) |
| `chicago18` | History, philosophy, cultural studies, humanities (Notes-Bibliography or Author-Date) | [chicago18-format-guide.md](citations/chicago18-format-guide.md) |
| `mla9` | Literature, rhetoric, modern languages, arts criticism | [mla9-format-guide.md](citations/mla9-format-guide.md) |
| `author_year` | Author-date STEM/Geoscience/ACL/NeurIPS natbib `\citep{}` venues | Use consistent `(Author, Year)` / `\citep{}` + alphabetical References |

Never mix numeric and author-year styles in the same manuscript.

## 3. Section Writing Guides (Load On Demand)
| Section / Task | Guide |
| :--- | :--- |
| Literature Review / Related Work | [guides/literature-review-guide.md](guides/literature-review-guide.md) |
| Theoretical / Conceptual Framework | [guides/theoretical-framework-guide.md](guides/theoretical-framework-guide.md) |
| Methodology / Research Design | [guides/methodology-guide.md](guides/methodology-guide.md) |
| Analysis, Results & Discussion | [guides/analysis-discussion-guide.md](guides/analysis-discussion-guide.md) |
| Conclusion | [guides/conclusion-guide.md](guides/conclusion-guide.md) |
| Formatting, Tables & Figures | [guides/format-guide.md](guides/format-guide.md), [citations/table-figure-guide.md](citations/table-figure-guide.md) |
| Literature Authenticity Verification | [guides/verification-guide.md](guides/verification-guide.md) |
| Full-Paper Integration Review | [guides/integration-review-guide.md](guides/integration-review-guide.md) |

> **Discipline-aware section ordering**: Do NOT force HSS section ordering onto STEM/Medical IMRaD papers. STEM/Medical follow `Abstract → Introduction → Related Work (optional) → Method → Experiments/Results → Discussion → Conclusion → References`; Empirical HSS/Humanities follow `Abstract → Introduction → Background (optional) → Literature Review → Theoretical Framework → Methodology → Findings/Analysis → Discussion → Conclusion → References`.

## 4. Register & De-AI Baseline
- Pair with `skills/academic-deai/SKILL.md`, `references/craft/prose-tells-en.md`, `references/sources/zlab-guides/writing-guide-en.md`, and `scripts/thesis_scan.py --lang en`.
- Eliminate Kobak high-frequency LLM tells (*delve, pivotal, tapestry, multifaceted, holistic, transformative, groundbreaking, leverage, foster, elucidate, showcase, testament, realm, landscape*), empty contrast frames (*not just X, but Y*), and decorative em-dashes, while preserving LaTeX commands (`\cite*`, `\ref`, math), numerical precision, and domain terminology byte-for-byte.
