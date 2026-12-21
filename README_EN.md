# Research Writing Assistant

> 📄 中文版: [README.md](README.md) · 📜 Changelog: [CHANGELOG.md](CHANGELOG.md)

Turn academic writing from one-off chat sessions into a knowledge-base-grounded, gate-verified engineering workflow. Beyond a step-by-step writing SOP, this skill collection packages hard-won practical habits for academic papers: restrained de-AI editing, reproducible publication figures, polishing, literature synthesis, and reviewer rebuttals.  
Designed for undergraduates, Master's/PhD students, and researchers, v5.0.0 upgrades the initial full-paper generator with local knowledge-base grounding and orthogonal routing. It covers both fast single-passage edits (de-AI, CN-to-EN academic rewriting, polishing) and full-length journal papers, multi-chapter theses, standalone surveys, and proposals.

---

## Why the v5.0.0 Knowledge-Base Upgrade

In day-to-day academic writing and de-AI work, most writing skills repeatedly fail in four predictable ways:

1. Forgetting earlier chapters: By Chapter 3 or 4 of a long thesis, the model redefines acronyms, mixes stale experiment numbers, or invents ablations that never ran.
2. Ignoring your own materials: Even when you have literature notes, real metric tables, source scripts, prior manuscripts, and advisor feedback sitting locally, the draft still reads like a generic slide deck.
3. Destructive de-AI rewriting: Blanket word bans push academic prose toward slang, strip away technical qualifiers, alter equations or statistical scopes, leave obvious Chinese-English/Chinese-number spacing tells intact, or over-edit passages that already read naturally.
4. One-size-fits-all gates: Heavy form-filling checklists designed for small models turn into pure overhead on Claude, GPT, or Gemini; removing gates completely lets smaller models drift off track.

After hitting these walls repeatedly, one lesson stands out: the skill itself matters far less than the knowledge base you assemble around your own paper. That knowledge base holds your downloaded papers, real experiment tables, prior drafts, advisor notes, and submission guidelines. Prepare those materials first, state your constraints clearly, and the workflow becomes dramatically more reliable.

---

## What Makes v5.0.0 Practical

### Thin Local Memory Cards Keep Multi-Chapter Writing Grounded

When dozens of papers, multiple experimental tables, and older drafts sit in one folder, dumping everything into chat wastes context and mixes stale numbers. In v5.0.0, every full paper project maintains four compact files under `<project>/.paper/` to move long-horizon memory out of chat history and onto disk.

`core-facts.md` stays strictly within 1,200 Chinese characters (or concise English equivalents) and freezes the core research contradiction, verified single-source metrics, locked terminology/symbols, and forbidden stale files; every drafting turn reads it first. `kb-index.md` maps local literature, data tables, prior drafts, and templates to target chapters with explicit trust tiers (`T1` verified measurements/code, `T2` reviewed notes/drafts, `T3` exploratory notes whose numbers must not be copied verbatim, and `T0` deprecated/mock files that must never be cited), plus a conflict adjudication table whenever two versions disagree on a number. After each chapter is confirmed, 6–10 lines are appended to `chapter-memory.md` tracking newly defined acronyms, symbols, cited keys, reported numbers, and promises left for later chapters. Style is anchored in `voice-profile.md` by sampling 2–4 verbatim paragraphs from your own strongest drafts or target journal articles, paired with a strict fact-isolation rule so the model learns sentence rhythm and citation placement without carrying sample numbers into a new chapter.

### Clean Routing Instead of Forcing One Pipeline Everywhere

Early versions pushed a single-paragraph polish and a 30,000-word Master's thesis through the same rigid questionnaire. v5.0.0 separates task mode, language, genre, and discipline cleanly.

Single-passage de-AI polishing, CN-to-EN academic rewriting, outline drafting, and individual reviewer replies take the `quick` fast track with zero `.paper/` setup. Full journal/conference papers, multi-chapter theses, standalone surveys, and proposals run in `project` mode. Chinese and English tracks stay decoupled so you can discuss in Chinese while writing publication-ready English manuscripts. On the English side, v5.0.0 adds an IEEE/Springer/Nature/ACM numeric citation guide alongside APA 7, MLA 9, and Chicago 18, while the Chinese track supports GB/T 7714 sequential numbering, author-year social science journals, and legal/humanities footnotes. Genre and discipline playbooks are no longer decorative: journal papers stay tight (250–400 Chinese chars / 150–250 English words abstract), theses support cross-chapter continuity and restructuring a published journal paper into thesis chapters, surveys organize literature along mechanism axes instead of paper-by-paper summaries, and STEM, Medical (CONSORT/STROBE/PRISMA/STARD/CARE/ARRIVE and ethics/CI reporting), Law, Empirical Social Sciences, and Humanities each follow their own argumentation conventions rather than forcing IMRaD onto every field.

### Two Gate Profiles (`light` vs `strict`)

Setting `gate_profile` in `.paper/meta.json` (or passing `--profile light|strict` on the CLI) scales enforcement to the model you use. Frontier models such as Claude, GPT, and Gemini default to `light` mode, keeping the four `.paper/` memory/voice cards and objective verification scripts (punctuation, CJK spacing, citation order, protected-span integrity, contamination firewall) while skipping task packets, paragraph blueprints, and form-heavy audits. Lighter or smaller models switch to `strict` mode to enforce preparation artifacts, task packets, paragraph blueprints, four-pass review reports, and hard blocking on single-occurrence AI clichés.

### Restrained De-AI Polishing That Protects Facts and Formulas

The fused `academic-deai` skill classifies each paragraph by factual risk before touching a word. Passages that already read naturally receive a `不改` (no edit) verdict and remain byte-identical, preventing over-correction. Dense equations, experimental parameters, and quantitative results allow only light outer-shell trimming (`仅微调`). Background, literature review, and discussion paragraphs allow full rhythm restructuring (`安全重写`), and hybrid paragraphs such as abstracts or introductions embedding inline math/metrics authorize outer rewriting while byte-locking every embedded span.

For Chinese manuscripts, `thesis_scan.py` enforces a dedicated `cjkspace` hard gate forbidding AI-style spaces between Chinese characters and ASCII letters/digits (writing `采用Transformer模型`, `包含1200条事件`, `表3汇报了` rather than `采用 Transformer 模型`). High-risk statistical traps such as percentage points misstated as relative percentages or untested claims of "significance" are never silently altered; they go straight into the human review list. After editing, `protected_diff.py` verifies byte-level preservation of numbers, units, inline/block math, LaTeX `\cite*`/`\ref`, citation keys, statistical expressions, and locked terms. In `project` mode, only clean prose is written back to chapter files while the audit report appends idempotently to `.paper/deai-audit.md`.

### Practical Research Tooling Included

Data plots are generated through reproducible local Python scripts (`figures-python`), while architecture and mechanism diagrams use structured prompts (`figures-diagram`); before submission, `coldread_packet.py` builds an isolated figure-and-caption packet for blind visual review. Literature workflows combine multi-source search (`scholar_search.py`), three-source authenticity checks across Crossref, OpenAlex, and Semantic Scholar (`verify_literature.py`, with an `--offline` schema check that never fakes online verification), and deterministic first-appearance citation numbering (`cite_number.py` for GB/T 7714 and IEEE).

---

## Supported Platforms and Installation

### Chinese Agent Platforms (Direct ZIP Import)

Most domestic Agent platforms that support Skills (such as Doubao, Coze, Trae, Qoder, and desktop Agent clients) accept a local ZIP archive directly:

1. Click `Code` → `Download ZIP` on the GitHub repository page.
2. Open your platform's Skills management page and import the downloaded ZIP file.
3. If the platform expects `SKILL.md` at the root of the archive, unzip the download, enter `research-writing-skill/`, and re-zip its contents directly before importing.

### CLI and IDE Coding Agents

| Platform | Installation | Guide |
| :--- | :--- | :--- |
| OpenCode | Clone to `~/.config/opencode/skills/research-writing-skill`, or add `research-writing-assistant@git+https://github.com/Norman-bury/research-writing-skill.git` to `plugin` in `opencode.json` | [.opencode/INSTALL.md](.opencode/INSTALL.md) |
| Claude Code | Load as a local plugin (`.claude-plugin/plugin.json` with `SessionStart` hook) or place `skills/` in your global skills directory | `.claude-plugin/plugin.json` |
| Cursor | Enable via `.cursor-plugin/plugin.json` and `hooks/hooks-cursor.json`, or reference `SKILL.md` in project rules | `.cursor-plugin/plugin.json` |
| Codex | Clone the repository, symlink `skills/` to `~/.agents/skills/research-writing`, and restart Codex | [.codex/INSTALL.md](.codex/INSTALL.md) |
| Gemini CLI | Keep `GEMINI.md` in the workspace root to load the entry router automatically | `GEMINI.md` |
| Other Agents | Clone alongside your paper workspace and instruct the agent to read `SKILL.md` or `AGENTS.md` first | `SKILL.md` / `AGENTS.md` |

Clone via Git:

```bash
git clone https://github.com/Norman-bury/research-writing-skill.git
```

---

## Two Everyday Workflows

### Workflow A: Quick Single-Passage Editing (De-AI, Polishing, CN-to-EN, Rebuttal)

No `.paper/` folder is needed. Paste the passage and state your constraints directly—for example, asking the agent to run `academic-deai` on an introduction paragraph while keeping all equations, metrics, and citations byte-identical, or to reconstruct raw Chinese experimental notes into restrained IEEE or APA 7 academic English. If the source text already reads cleanly, the skill reports `no edit` rather than forcing unnecessary rewrites.

### Workflow B: Full Papers, Multi-Chapter Theses, and Standalone Surveys

Start by putting your own materials into one local project directory: literature PDFs and notes, experiment CSVs and scripts, prior drafts or small papers, advisor comments, and institutional templates.

Next, scan the folder and initialize `<project>/.paper/` (either ask the agent to do it or run `kb_init.py` directly):

```bash
python3 scripts/kb_init.py /path/to/your-paper --lang en --genre journal_conf --discipline stem --profile light
```

Spend a few minutes with the agent reviewing three items: freeze your core research tension, true metrics, and locked terms in `core-facts.md`; mark deprecated drafts or mock data as `T0` and resolve any conflicting numbers in `kb-index.md`; copy 2–4 strong paragraphs from your own manuscripts or target journals into `voice-profile.md`, confirm the outline, and set `outline_confirmed` to `true` in `.paper/meta.json`.

Draft one chapter (or major thesis section) at a time. Before writing, the agent reads `core-facts.md`, `chapter-memory.md`, `voice-profile.md`, and the chapter's mapped `T1`/`T2` sources, writing clean prose to `chapters/`. Once you confirm a chapter, append 6–10 lines to `chapter-memory.md` and proceed to the next.

Before delivery, run the stage gates (reporting only `PASS`, `BLOCKED`, or `DRAFT_ONLY`):

```bash
make -C /path/to/research-writing-skill PROJECT=/path/to/your-paper prepare
make -C /path/to/research-writing-skill PROJECT=/path/to/your-paper write
make -C /path/to/research-writing-skill PROJECT=/path/to/your-paper review
make -C /path/to/research-writing-skill PROJECT=/path/to/your-paper status
```

Standalone utility scripts:

```bash
# Scan draft (language, citation style, and light/strict profile aware)
python3 scripts/thesis_scan.py chapters/01-intro.md --lang en --citation-style ieee_numeric --profile light

# Verify zero loss of protected equations, metrics, citations, and locked terms
python3 scripts/protected_diff.py old.md new.md --lock /path/to/your-paper/.paper/lock-terms.txt

# Resolve [@key] drafting tags into sequential [1], [2]... citations and reference list
python3 scripts/cite_number.py chapters/01-intro.md --refs /path/to/your-paper/.paper/refs.json --style ieee --out numbered.md --bib refs.md

# Verify candidate references against Crossref, OpenAlex, and Semantic Scholar (add --offline when offline)
python3 scripts/verify_literature.py /path/to/your-paper/.paper/candidates.json --out /path/to/your-paper/.paper/verified_refs.json
```

Once checks pass, export to your LaTeX template in `latex-templates/` for compilation, or paste clean prose into your institution's `.docx` template (or convert with `pandoc draft.md --reference-doc=template.docx -o draft.docx`) and finish final table-of-contents, header/footer, and cross-reference checks in Word.

---

## Sample Figures (Real Outputs)

Data plots are rendered locally via reproducible Python scripts from `figures-python`:

<p align="center">
  <img src="img/python-miou-comparison.png" alt="Local Python plot sample: validation mIoU comparison" width="48%">
  <img src="img/python-training-loss-comparison.png" alt="Local Python plot sample: training loss comparison" width="48%">
</p>

Flowcharts and architecture diagrams use structured prompts from `figures-diagram`:

<p align="center">
  <img src="img/gemini-federated-calibration-diagram.png" alt="Diagram sample: federated calibration pipeline" width="48%">
  <img src="img/gemini-mask2former-decoder-diagram.png" alt="Diagram sample: Mask2Former decoder mechanism" width="48%">
</p>

---

## Boundaries

1. Zero fabrication: citations, DOIs, statutes, experimental numbers, and statistical tests must be traceable; missing evidence stays explicitly marked with placeholders.
2. Markdown or LaTeX working drafts by default: plain-text chapters work cleanly with version control and automated gates; final `.docx` template styling and Word fields are best completed at delivery time.
3. Automated checks never replace author sign-off: stage gates, cold-read packets, and four-pass reviews catch mechanical and structural defects, while scientific validity remains the author's responsibility.

---

## Repository Overview

```text
research-writing-skill/
├── SKILL.md / AGENTS.md / CLAUDE.md / GEMINI.md   # Multi-platform entry points
├── Makefile                                       # Unified gate and test runner
├── CHANGELOG.md                                   # Release history
├── .claude-plugin/  .cursor-plugin/  .codex/  .opencode/  hooks/
├── skills/                   # Modular skills (routing, kb-grounding, academic-deai, chapters, figures, review)
├── tracks/                   # Chinese and English writing guides + 7 citation styles
├── genres/                   # Playbooks for journal/conf, thesis, review, and proposal
├── disciplines/              # STEM, Medical, Law, Empirical HSS, and Humanities guides
├── templates/project-init/   # Generic <project>/.paper/ starter templates
├── references/               # Craft booklets (craft/) and attributed external sources (sources/)
├── scripts/                  # Stdlib Python gate, scanner, numbering, diff, verification, and KB init tools
├── tests/                    # 36 automated unit tests (run via `make test`)
├── regression/cases/         # Cross-disciplinary ZH/EN de-AI regression benchmarks
├── latex-templates/          # User-provided LaTeX templates
└── img/                      # Sample figures and community QR code
```

---

## Community and Attribution

For discussion on paper structure, knowledge-base organization, de-AI calibration, figure scripts, or template setup, feel free to join the QQ study group:

QQ Group: 827924233

<p align="center">
  <img src="img/qq-research-writing-group.jpg" alt="Research Writing Discussion QQ Group" width="260">
</p>

Selected writing rules and reference materials draw on Princeton ZLab (CC-BY-4.0), Prof. Yu Jing's open academic writing lectures, and open-source academic writing workflows. Full attribution and licensing details are documented in [references/sources/ATTRIBUTION.md](references/sources/ATTRIBUTION.md).

---

## Version

- Version: 5.0.0
- Updated: 2026-12-21
