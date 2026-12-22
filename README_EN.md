# Research Writing Assistant

> 📄 中文版: [README.md](README.md) · 📜 Changelog: [CHANGELOG.md](CHANGELOG.md)

Turn academic writing from one-off chat sessions into a knowledge-base-grounded, gate-verified engineering workflow. Beyond a step-by-step writing SOP, this skill collection packages hard-won practical habits for academic papers: restrained de-AI editing, reproducible publication figures, polishing, literature synthesis, and reviewer rebuttals.  
Designed for undergraduates, Master's/PhD students, and researchers, v5.1.0 upgrades the system with full-coverage knowledge-base auditing and zero-dependency `.docx`/`.pdf` digesting, a unified cross-platform stdlib Python CLI (`scripts/rw.py`), a streamlined 10-skill architecture, and zero-noise conditional hooks. It covers both fast single-passage edits (de-AI, CN-to-EN academic rewriting, polishing) and full-length journal papers, multi-chapter theses, standalone surveys, and proposals.

---

## Why the v5.0.0 Knowledge-Base Upgrade

In day-to-day academic writing and de-AI work, most writing skills repeatedly fail in four predictable ways:

1. Forgetting earlier chapters: By Chapter 3 or 4 of a long thesis, the model redefines acronyms, mixes stale experiment numbers, or invents ablations that never ran.
2. Ignoring your own materials: Even when you have literature notes, real metric tables, source scripts, prior manuscripts, and advisor feedback sitting locally, the draft still reads like a generic slide deck.
3. Destructive de-AI rewriting: Blanket word bans push academic prose toward slang, strip away technical qualifiers, alter equations or statistical scopes, leave obvious Chinese-English/Chinese-number spacing tells intact, or over-edit passages that already read naturally.
4. One-size-fits-all gates: Heavy form-filling checklists designed for small models turn into pure overhead on Claude, GPT, or Gemini; removing gates completely lets smaller models drift off track.

After hitting these walls repeatedly, one lesson stands out: the skill itself matters far less than the knowledge base you assemble around your own paper. That knowledge base holds your downloaded papers, real experiment tables, prior drafts, advisor notes, and submission guidelines. Prepare those materials first, state your constraints clearly, and the workflow becomes dramatically more reliable.

---

## What Makes v5.1.0 Practical

### Full-Coverage Local Knowledge Base & Zero-Dependency Document Digesting

When dozens of papers, multiple experimental tables, and older drafts sit in one folder, dumping everything into chat wastes context and mixes stale numbers. v5.1.0 strengthens the local knowledge-base foundation in four concrete ways:

- **No-truncation workspace scan + automatic bulk folding**: Removes the legacy 120-file scan cap so large thesis directories never silently drop later folders, while automatically collapsing directories with >15 media/data files into compact summary rows.
- **Live coverage auditing (`rw.py audit-kb`)**: Reports exact high-signal coverage (`coverage_pct`), unindexed documents, and missing `kb_roots` in `.paper/meta.json`.
- **Zero-dependency `.docx` and multi-backend `.pdf` digesting (`rw.py digest`)**: Extracts paragraphs and tables from `.docx` using pure Python stdlib XML, and reads `.pdf` files via `pymupdf` → `pypdf` → `pdfplumber` → `pdftotext` → macOS `PDFKit` fallback.
- **Four compact `.paper/` memory & voice cards**: `core-facts.md` (≤1,200 Chinese chars) freezes core scope, verified metrics, locked terms, and forbidden stale files; `kb-index.md` assigns `T1 > T2 > T3 > T0` trust tiers and adjudicates multi-version number conflicts; `chapter-memory.md` appends 6–10 continuity lines per completed chapter; `voice-profile.md` anchors style on 2–4 verbatim paragraphs from your strongest manuscripts with a strict fact-isolation rule.

### Clean Routing Instead of Forcing One Pipeline Everywhere

Early versions pushed a single-paragraph polish and a 30,000-word Master's thesis through the same rigid questionnaire. v5.0.0 separates task mode, language, genre, and discipline cleanly.

Single-passage de-AI polishing, CN-to-EN academic rewriting, outline drafting, and individual reviewer replies take the `quick` fast track with zero `.paper/` setup. Full journal/conference papers, multi-chapter theses, standalone surveys, and proposals run in `project` mode. Chinese and English tracks stay decoupled so you can discuss in Chinese while writing publication-ready English manuscripts. On the English side, v5.0.0 adds an IEEE/Springer/Nature/ACM numeric citation guide alongside APA 7, MLA 9, and Chicago 18, while the Chinese track supports GB/T 7714 sequential numbering, author-year social science journals, and legal/humanities footnotes. Genre and discipline playbooks are no longer decorative: journal papers stay tight (250–400 Chinese chars / 150–250 English words abstract), theses support cross-chapter continuity and restructuring a published journal paper into thesis chapters, surveys organize literature along mechanism axes instead of paper-by-paper summaries, and STEM, Medical (CONSORT/STROBE/PRISMA/STARD/CARE/ARRIVE and ethics/CI reporting), Law, Empirical Social Sciences, and Humanities each follow their own argumentation conventions rather than forcing IMRaD onto every field.

### Two Gate Profiles (`light` vs `strict`)

Setting `gate_profile` in `.paper/meta.json` (or passing `--profile light|strict` on the CLI) scales enforcement to the model you use. Frontier models such as Claude, GPT, and Gemini default to `light` mode, keeping the four `.paper/` memory/voice cards and objective verification scripts (punctuation, CJK spacing, citation order, protected-span integrity, contamination firewall) while skipping task packets, paragraph blueprints, and form-heavy audits. Lighter or smaller models switch to `strict` mode to enforce preparation artifacts, task packets, paragraph blueprints, four-pass review reports, and hard blocking on single-occurrence AI clichés.

### Restrained De-AI Polishing That Protects Facts and Formulas

The fused `academic-deai` skill classifies each paragraph by factual risk before touching a word. Passages that already read naturally receive a `不改` (no edit) verdict and remain byte-identical, preventing over-correction. Dense equations, experimental parameters, and quantitative results allow only light outer-shell trimming (`仅微调`). Background, literature review, and discussion paragraphs allow full rhythm restructuring (`安全重写`), and hybrid paragraphs such as abstracts or introductions embedding inline math/metrics authorize outer rewriting while byte-locking every embedded span.

For Chinese manuscripts, `thesis_scan.py` enforces a dedicated `cjkspace` hard gate forbidding AI-style spaces between Chinese characters and ASCII letters/digits (writing `采用Transformer模型`, `包含1200条事件`, `表3汇报了` rather than `采用 Transformer 模型`). High-risk statistical traps such as percentage points misstated as relative percentages or untested claims of "significance" are never silently altered; they go straight into the human review list. After editing, `protected_diff.py` verifies byte-level preservation of numbers, units, inline/block math, LaTeX `\cite*`/`\ref`, citation keys, statistical expressions, and locked terms. In `project` mode, only clean prose is written back to chapter files while the audit report appends idempotently to `.paper/deai-audit.md`.

### Streamlined 10-Skill Architecture, Unified Python CLI & Conditional Hooks

v5.1.0 consolidates 21 overlapping legacy modules into 10 clean, non-conflicting lifecycle and specialist skills (`using-research-writing`, `kb-grounding`, `research-planning`, `writing-chapters`, `literature-synthesis`, `academic-deai`, `experiment-and-stats`, `figures-and-diagrams`, `peer-review-and-revision`, `manuscript-delivery`), eliminates legacy domain/tool hardcoding, and adds institutional `.docx` delivery plus structured advisor/reviewer revision workflows.

All automation now runs through one stdlib Python CLI (`scripts/rw.py`), replacing `Makefile` and shell/PowerShell wrappers across macOS, Linux, Windows, and sandboxes—including rolling pre-edit snapshots (`rw.py snapshot`, keeping the last 5) and unified state tracking in `.paper/state.json`. `hooks/run-hook.cmd` is now a true cross-platform polyglot script backed by `hooks/rw_hook.py` that exits silently outside paper projects and injects a lightweight handover banner only when `.paper/meta.json` is detected.

### Practical Research Tooling Included

Data plots are generated via reproducible local Python scripts (`figures-and-diagrams`), while architecture and mechanism diagrams prefer editable vector formats (SVG/Mermaid/TikZ/Draw.io) or structured prompts; before submission, `rw.py coldread` builds an isolated figure-and-caption packet for blind visual review. Literature workflows combine multi-source search (`scholar_search.py`), three-source authenticity checks (`rw.py verify-refs`, with `--offline` schema validation that never fakes online verification), multi-chapter sequential citation validation, and deterministic first-appearance numbering (`rw.py cite` for GB/T 7714 and IEEE).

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

Next, scan the folder, audit coverage, and initialize `<project>/.paper/` via the unified CLI:

```bash
# Full-workspace scan & .paper/ initialization (no 120-file cap, auto-folds bulk figure folders)
python3 scripts/rw.py init /path/to/your-paper --lang en --genre journal_conf --discipline stem --profile light

# Audit high-signal KB coverage and kb_roots
python3 scripts/rw.py audit-kb /path/to/your-paper

# Extract text/tables from local .docx (stdlib) or .pdf files
python3 scripts/rw.py digest /path/to/your-paper/notes.docx
```

Spend a few minutes with the agent reviewing three items: freeze your core research scope, true metrics, and locked terms in `core-facts.md`; mark deprecated drafts or mock data as `T0` and resolve any conflicting numbers in `kb-index.md`; copy 2–4 strong paragraphs from your own manuscripts or target journals into `voice-profile.md`, confirm the outline, and set `outline_confirmed` to `true` in `.paper/meta.json`.

Draft one chapter (or major thesis section) at a time. Before writing, the agent reads `core-facts.md`, `chapter-memory.md`, `voice-profile.md`, and the chapter's mapped `T1`/`T2` sources, writing clean prose to `chapters/`. Once you confirm a chapter, append 6–10 lines to `chapter-memory.md` and proceed to the next.

Before delivery, run the unified CLI gates (reporting only `PASS`, `BLOCKED`, or `DRAFT_ONLY` into `.paper/state.json`):

```bash
# Run full stage gates & view live status
python3 scripts/rw.py check /path/to/your-paper --stage all
python3 scripts/rw.py status /path/to/your-paper

# Rolling pre-edit snapshot (keeps last 5) & protected-span diff check
python3 scripts/rw.py snapshot /path/to/your-paper/chapters/01-intro.md
python3 scripts/rw.py diff /path/to/your-paper/chapters/01-intro.md

# Check multi-chapter citations or freeze [@key] into [1], [2]... + bibliography
python3 scripts/rw.py cite chapters/01-intro.md --refs /path/to/your-paper/.paper/refs.json --style ieee --out numbered.md --bib refs.md

# Verify candidate references against Crossref, OpenAlex, and Semantic Scholar (add --offline when offline)
python3 scripts/rw.py verify-refs /path/to/your-paper/.paper/candidates.json --out /path/to/your-paper/.paper/verified_refs.json

# Run repository integrity check and full unit test suite
python3 scripts/rw.py test
```

Once checks pass, export to your LaTeX template in `latex-templates/` for compilation, or paste clean prose into your institution's `.docx` template (or convert with `pandoc draft.md --reference-doc=template.docx -o draft.docx`) and finish final table-of-contents, header/footer, and cross-reference checks in Word.

---

## Sample Figures (Real Outputs)

Data plots are rendered locally via reproducible Python scripts from `figures-and-diagrams`:

<p align="center">
  <img src="img/python-miou-comparison.png" alt="Local Python plot sample: validation mIoU comparison" width="48%">
  <img src="img/python-training-loss-comparison.png" alt="Local Python plot sample: training loss comparison" width="48%">
</p>

Flowcharts and architecture diagrams use editable vector specs or structured prompts from `figures-and-diagrams`:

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
├── CHANGELOG.md                                   # Release history
├── .claude-plugin/  .cursor-plugin/  .codex/  .opencode/
├── hooks/                    # Cross-platform conditional hooks (silent outside paper projects)
├── skills/                   # 10 consolidated lifecycle & specialist skills
├── tracks/                   # Chinese and English writing guides + 7 citation styles
├── genres/                   # Playbooks for journal/conf, thesis, review, and proposal
├── disciplines/              # STEM, Medical, Law, Empirical HSS, and Humanities guides
├── templates/project-init/   # Generic <project>/.paper/ starter templates
├── references/               # Craft booklets (craft/) and attributed external sources (sources/)
├── scripts/                  # Unified stdlib Python CLI (rw.py), KB audit/digest, scanner, numbering & verification
├── tests/                    # Automated unit test suite (run via `python3 scripts/rw.py test`)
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

- Version: 5.1.0
- Updated: 2026-12-22
