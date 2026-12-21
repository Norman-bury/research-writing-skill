# CLAUDE.md

This file provides guidance to Claude Code (`claude.ai/code`) when working in or using this repository.

## Project Purpose

This repository is a **multi-platform academic writing skill/plugin** supporting:
- **Two task modes**: `quick` (single-paragraph polishing, de-AI, CN→EN academic rewrite, rebuttal, outline) vs `project` (full journal/conference papers, multi-chapter theses, standalone surveys, proposals).
- **Two gate profiles**: `light` (recommended for frontier models such as Claude/GPT/Gemini — keeps the 4 `.paper/` memory/voice cards + objective verification scripts without heavy form-filling overhead) vs `strict` (for lightweight/smaller models — enforces full task packets, paragraph blueprints, capability-use audits, and expanded scanner blocking).
- **Orthogonal routing**: `zh | en` × `journal_conf | thesis | review | proposal` × `stem | medical | law | hss_empirical | hss_humanities`.

## Architecture Map

- `skills/` — Authoritative modular skill definitions:
  - `using-research-writing/` — Session entry router (injected via `hooks/session-start`).
  - `kb-grounding/` — Local knowledge-base ingestion (`T1/T2/T3/T0` trust tiers), anti-forgetting 4-card state (`.paper/core-facts.md`, `kb-index.md`, `chapter-memory.md`, `voice-profile.md`), and conflict adjudication.
  - `paper-orchestration/` — Multi-chapter stage orchestration respecting `strict` vs `light` profiles.
  - `brainstorming-research/` — Scoping and `.paper/` bootstrap.
  - `evidence-driven-writing/` & `literature-review/` — Literature retrieval, verification, and synthesis.
  - `writing-chapters/` & `writing-core/` — Chapter drafting and academic prose baselines.
  - `academic-deai/` — Risk-stratified, three-level (`不改` / `仅微调` / `安全重写`) de-AI polishing with byte-level span protection and KB voice calibration.
  - Specialized skills: `experiment-results-planning/`, `figures-python/`, `figures-diagram/`, `peer-review/`, `verification/`, `latex-output/`, `statistical-analysis/`, `writing-medical/`, `writing-law/`, `writing-humanities/`, `prompts-collection/`, `environment-setup/`.
- `tracks/{zh,en}/` — Language-specific writing guides and citation style rules (`gbt7714_numeric`, `ieee_numeric`, `apa7`, `mla9`, `chicago18`, `author_year`, `footnote`).
- `genres/` — Genre playbooks (`journal-conf.md`, `thesis.md`, `review.md`, `proposal.md`).
- `disciplines/` — 5 discipline playbooks + `hss-guides/`.
- `references/craft/` — On-demand craft booklets; `references/sources/` — ZLab & Yujing lecture references + `ATTRIBUTION.md`.
- `templates/project-init/` — Canonical generic templates copied into `<PROJECT>/.paper/`.
- `scripts/` — Pure-stdlib Python operational and verification tooling (`kb_init.py`, `gate.py`, `thesis_scan.py`, `cite_number.py`, `protected_diff.py`, `verify_literature.py`, `coldread_packet.py`, `run_ab.py`, `scholar_search.py`, `pdf_parser.py`, `check_integrity.py`, plus Windows PowerShell helpers `research_quality_gate.ps1` / `init_plan.ps1`).
- `tests/` — Automated `unittest` suite validating all scripts and regression invariants.
- `hooks/`, `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json` — Multi-platform plugin manifests and startup hooks.

## Non-Negotiable Invariants

1. **Zero fabrication**: Never invent citations, DOIs, statutes, dataset numbers, or statistical tests.
2. **Project isolation**: All manuscript state lives in `<PROJECT>/.paper/` (never leak personal thesis paths, terms, or references into this global skill repository).
3. **Prose ownership**: The primary agent writes manuscript prose continuously; subagents are reserved for independent cold-read, blind review, or verification.
4. **No tampering with gates**: When `gate.py` / `thesis_scan.py` / `protected_diff.py` fails, fix the manuscript or inputs — never weaken the checks.
5. **No contamination**: Never leak audit reports, process checklists, or meta instructions into manuscript body files.

## Common Commands

```bash
# Bootstrap a paper project's .paper/ memory cards
python3 scripts/kb_init.py /path/to/paper-project

# Run stage gates (PASS / BLOCKED / DRAFT_ONLY)
make -C . PROJECT=/path/to/paper-project prepare
make -C . PROJECT=/path/to/paper-project write
make -C . PROJECT=/path/to/paper-project review
make -C . PROJECT=/path/to/paper-project status

# Scan manuscript draft (language + citation style + profile aware)
python3 scripts/thesis_scan.py chapters/01-intro.md --lang zh --citation-style gbt7714_numeric --profile light

# Verify zero loss of protected facts/formulas/citations after editing
python3 scripts/protected_diff.py old.md new.md --lock /path/to/paper-project/.paper/lock-terms.txt

# Verify repository integrity & run full script test suite
python3 scripts/check_integrity.py
python3 -m unittest discover -s tests -v
```
