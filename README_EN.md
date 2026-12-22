# Research Writing Assistant

> 📄 中文版: [README.md](README.md) · 📜 Changelog: [CHANGELOG.md](CHANGELOG.md)

A local-knowledge-base and stdlib-Python academic writing skill set for undergraduates, Master's/PhD students, and researchers. Instead of generating an entire paper from one long prompt, it indexes your own local papers, experiment tables, and prior drafts, tracks continuity through plain files under `.paper/`, and checks formatting, citations, and numerical integrity with local Python scripts. It covers quick single-passage polishing as well as full journal papers and multi-chapter theses.

---

## Why Local Knowledge Base First

Anyone who has actually written a long paper with an AI assistant runs into the same concrete problems. By Chapter 3 or 4, early conversation history drops out of context: the model redefines acronyms, mixes numbers from older drafts, or invents experiments that were never run. Even when your folder already holds PDF papers, real metric tables, and advisor comments, the tool often misses half the directory or fails to open Word and PDF files due to missing dependencies. When polishing to remove AI phrasing, blanket word bans easily break equations or statistical claims while leaving obvious issues such as spaces between Chinese text and ASCII characters untouched.

After using this workflow on real chapters, one point stands out: a skill only fixes the process; what actually decides whether a manuscript is submittable is the local material you assemble yourself. Gather your papers, organize your metric tables, and settle your terminology first, then let the assistant write against those files.

---

## Core Design

### 1. Local Knowledge Base: Full Scan, Direct Reading, Cross-Chapter Continuity

Directory scanning removes the earlier 120-file cap so large thesis workspaces are indexed completely; subfolders containing many loose figures or intermediate data files are collapsed into one summary row so the index stays readable. Run `rw.py audit-kb` at any time to check whether important files (PDFs, data tables, drafts) or directories were missed.

Because many notes and drafts are stored as Word or PDF files that agents often fail to open, `rw.py digest` extracts `.docx` paragraphs and tables using Python's standard library alone, and reads `.pdf` files by falling back across available local tools (`pymupdf`, `pypdf`, `pdfplumber`, `pdftotext`, or macOS `PDFKit`) with minimal setup.

Each project keeps four small files under `.paper/` instead of relying on chat memory: `core-facts.md` (kept concise) freezes the core research question, verified numbers, locked terms, and files not to cite; `kb-index.md` maps local materials by chapter with trust tiers (`T1` down to `T0`) and records conflict decisions when older and newer files disagree; `chapter-memory.md` appends 6 to 10 lines after each completed chapter (first-defined acronyms, used citations, reported numbers) so a fresh session picks up cleanly; `voice-profile.md` stores 2 to 4 verbatim paragraphs from your strongest drafts or target journal articles to match writing cadence while explicitly isolating sample numbers from new chapters.

### 2. Separate Workflows by Task and Model Capability

Editing one abstract and writing a 30,000-word thesis should not share one heavy pipeline. Single-passage de-AI polishing, Chinese-to-English academic rewriting, and single reviewer replies use `quick` mode with no `.paper/` folder required; full journal papers, multi-chapter theses, standalone surveys, and proposals use `project` mode.

Chinese and English tracks stay independent so you can discuss ideas in Chinese while drafting in English. Citation formats are maintained separately: IEEE sequential numbering, APA 7, MLA 9, and Chicago 18 on the English side; GB/T 7714 numeric, author-year, and legal/humanities footnotes on the Chinese side. Genres and disciplines follow their own conventions—compact journal papers, chapter-by-chapter theses (including restructuring a published journal paper into thesis chapters), mechanism-organized surveys, medical reporting checklists (CONSORT, STROBE, PRISMA, STARD, CARE, ARRIVE) with effect sizes and 95% CIs, and native argumentation for law and humanities rather than forcing IMRaD everywhere.

Check strictness switches via `gate_profile` in `.paper/meta.json` (or `--profile` on the command line). Stronger models such as Claude, GPT, or Gemini default to `light` mode, keeping `.paper/` files and objective script checks without extra form-filling overhead. Smaller or lighter models switch to `strict` mode to turn on stricter cliché checks, source-pool validation, four-pass review reports, and standalone figure checks.

### 3. Restrained De-AI That Protects Equations and Numbers

Before editing, `academic-deai` classifies each paragraph by factual risk. Paragraphs that already read cleanly are skipped verbatim (`不改`) to avoid over-editing. Dense derivations, experimental parameters, and quantitative results allow only light outer-sentence trimming (`仅微调`) without touching equations or metrics. Background, literature review, and discussion allow broader rewriting (`安全重写`); mixed paragraphs such as abstracts or introductions containing formulas or metrics rewrite only the outer wording while locking every embedded span.

For Chinese drafts, spaces between Chinese characters and ASCII abbreviations or digits are checked directly by script. Ambiguous percentage-point claims or untested claims of statistical significance are never altered silently; they are logged for human review. Run `rw.py snapshot` before editing (keeps the latest 5 snapshots) and `rw.py diff` afterward to verify that equations, LaTeX commands, numbers, units, citation keys, and locked terms remain unchanged. In `project` mode, edit logs and review items go only into `.paper/deai-audit.md`, never into manuscript body files.

### 4. Streamlined Structure: 10 Skills, Single CLI, Quiet Hooks

Twenty-one overlapping legacy modules are consolidated into 10 distinct skills, dropping hardcoded conda environments and fixed statistical software while adding institutional Word (`.docx`) delivery and cross-chapter revision propagation for advisor and reviewer comments.

All command-line tools now run through one stdlib Python script (`scripts/rw.py`), replacing `Makefile` and shell/PowerShell wrappers across macOS, Linux, Windows, and sandboxes, with unified status recorded in `.paper/state.json`. The scanner and citation checker skip Markdown tables, blockquotes, keyword lines, and multi-panel captions, and check sequential numbering across multiple chapters without false resets. `hooks/run-hook.cmd` works across all three OS families, stays completely silent outside paper projects, and activates only when `.paper/meta.json` is present.

Data plots prefer local reproducible Python scripts; architecture and mechanism diagrams prefer editable vector formats (such as SVG or Mermaid) or structured drawing prompts, backed by `rw.py coldread` for isolated figure-and-caption checks. Literature tooling includes multi-source search, three-source verification (`--offline` checks structure only without faking online verification), and first-appearance sequential numbering via `rw.py cite`.

---

## Installation

### Chinese Agent Platforms (Direct ZIP Import)

If you prefer not to use a terminal—or work in Doubao, Coze, Trae, Qoder, or similar Skills-enabled clients:

1. Click `Code` → `Download ZIP` on this GitHub page.
2. Open your platform's Skills management view and import the ZIP archive.
3. If the platform expects `SKILL.md` directly at the archive root, unzip the download, enter `research-writing-skill/`, and re-zip its contents before importing.

### CLI and IDE Coding Tools

| Platform | Setup | Guide |
| :--- | :--- | :--- |
| OpenCode | Clone to `~/.config/opencode/skills/research-writing-skill`, or add `research-writing-assistant@git+https://github.com/Norman-bury/research-writing-skill.git` to `plugin` in `opencode.json` | [.opencode/INSTALL.md](.opencode/INSTALL.md) |
| Claude Code | Load as a local plugin (`.claude-plugin/plugin.json` with conditional hooks) or place `skills/` in your global skills directory | `.claude-plugin/plugin.json` |
| Cursor | Enable via `.cursor-plugin/plugin.json` and `hooks/hooks-cursor.json`, or reference `SKILL.md` in project rules | `.cursor-plugin/plugin.json` |
| Codex | Clone and symlink `skills/` to `~/.agents/skills/research-writing`, then restart Codex | [.codex/INSTALL.md](.codex/INSTALL.md) |
| Gemini CLI | Keep `GEMINI.md` in the workspace root to load the entry router automatically | `GEMINI.md` |
| Other Tools | Clone beside your paper workspace and ask the assistant to read `SKILL.md` or `AGENTS.md` first | `SKILL.md` / `AGENTS.md` |

Clone via Git:

```bash
git clone https://github.com/Norman-bury/research-writing-skill.git
```

---

## How to Use

### Scenario A: Quick Single-Passage Edits

No project setup is needed. Paste your passage and state the goal—for example, running `academic-deai` on an introduction paragraph while keeping equations, metrics, and citations untouched, or rewriting Chinese experimental notes into IEEE or APA 7 English. If a paragraph already reads cleanly, the skill leaves it unchanged.

### Scenario B: Full Journal Papers, Theses, or Surveys

Put your PDFs, notes, experiment data, scripts, prior drafts, and institutional templates into one paper folder, then run through four steps (the assistant can execute all commands for you):

```bash
# 1. Full-workspace scan & .paper/ initialization, followed by coverage audit
python3 scripts/rw.py init /path/to/your-paper --lang en --genre journal_conf --discipline stem --profile light
python3 scripts/rw.py audit-kb /path/to/your-paper

# 2. Extract text and tables from local .docx (stdlib) or .pdf files
python3 scripts/rw.py digest /path/to/your-paper/notes.docx
```

Spend a few minutes confirming three items with the assistant: lock verified numbers and terms in `core-facts.md`; mark obsolete or mock files as `T0` and resolve conflicting numbers in `kb-index.md`; add 2 to 4 strong sample paragraphs to `voice-profile.md`. Once the outline is settled, set `outline_confirmed` to `true` in `.paper/meta.json`.

Draft one chapter at a time and append 6 to 10 lines to `chapter-memory.md` after each chapter is confirmed. Run checks, edit snapshots, and final citation numbering through `rw.py`:

```bash
# 3. Stage checks & live status (reads lang, citation style, and light/strict from meta.json)
python3 scripts/rw.py check /path/to/your-paper --stage all
python3 scripts/rw.py status /path/to/your-paper

# 4. Snapshot before edits and verify equations, numbers, citation keys, and locked terms afterward
python3 scripts/rw.py snapshot /path/to/your-paper/chapters/01-intro.md
python3 scripts/rw.py diff /path/to/your-paper/chapters/01-intro.md

# 5. Check multi-chapter citation order or generate sequential [1], [2]... + bibliography
python3 scripts/rw.py cite chapters/01-intro.md --refs /path/to/your-paper/.paper/refs.json --style ieee --out numbered.md --bib refs.md

# 6. Verify candidate references (add --offline when offline) & run repository self-tests
python3 scripts/rw.py verify-refs /path/to/your-paper/.paper/candidates.json --out /path/to/your-paper/.paper/verified_refs.json
python3 scripts/rw.py test
```

Once checks pass, place your journal or university LaTeX template in `latex-templates/` to build a compilable project, or paste clean prose into an official `.docx` template (or convert via `pandoc draft.md --reference-doc=template.docx -o draft.docx`) and finish final table-of-contents, header/footer, and cross-reference checks in Word.

---

## Sample Figures (Real Outputs)

Data plots are drawn locally via reproducible Python scripts from `figures-and-diagrams`:

<p align="center">
  <img src="img/python-miou-comparison.png" alt="Local Python plot sample: validation mIoU comparison" width="48%">
  <img src="img/python-training-loss-comparison.png" alt="Local Python plot sample: training loss comparison" width="48%">
</p>

Flowcharts and architecture diagrams prefer editable vector specs or structured drawing prompts from `figures-and-diagrams`:

<p align="center">
  <img src="img/gemini-federated-calibration-diagram.png" alt="Diagram sample: federated calibration pipeline" width="48%">
  <img src="img/gemini-mask2former-decoder-diagram.png" alt="Diagram sample: Mask2Former decoder mechanism" width="48%">
</p>

---

## Boundaries and Repository Overview

Three clear boundaries apply before you start. First, never fabricate citations, DOIs, statutes, experimental numbers, or statistical tests; leave explicit gaps where source material is missing. Second, working drafts default to Markdown or LaTeX for clean version control and script checks, leaving final Word styling and field updates for delivery. Third, script checks, isolated figure checks, and four-pass reviews catch mechanical errors and inconsistencies, while scientific conclusions and academic responsibility remain with the author.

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
