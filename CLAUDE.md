# CLAUDE.md

This file provides guidance to Claude Code (`claude.ai/code`) when working in or using this repository.

## Project Purpose

A **modern, cross-platform academic writing skill system** designed for both frontier models (`light` profile) and lightweight models (`strict` profile):
- **Two modes**: `quick` (zero-friction single-passage de-AI, polishing, CN↔EN academic reconstruction, single rebuttal, single plot/search — no `.paper/` created) vs `project` (full journal/conference papers, multi-chapter theses, standalone surveys, proposals, revisions — State-on-Disk in `<PROJECT>/.paper/`).
- **Orthogonal routing**: `zh | en` × `journal_conf | thesis | review | proposal` × `stem | medical | law | hss_empirical | hss_humanities`.
- **Full-coverage Knowledge Base grounding**: No-truncation workspace scanning (`rw.py init`), automatic bulk media-folder folding, high-signal coverage auditing (`rw.py audit-kb`), zero-dependency `.docx` / multi-backend `.pdf` text extraction (`rw.py digest`), and four anti-forgetting & voice cards (`core-facts.md`, `kb-index.md`, `chapter-memory.md`, `voice-profile.md`).

## Architecture Map

- `skills/` — 10 non-overlapping lifecycle & specialist skills (progressive disclosure):
  - **Core lifecycle**: `using-research-writing/`, `kb-grounding/`, `research-planning/`, `writing-chapters/`, `peer-review-and-revision/`, `manuscript-delivery/`.
  - **Specialists**: `literature-synthesis/`, `academic-deai/`, `experiment-and-stats/`, `figures-and-diagrams/`.
- `tracks/{zh,en}/` — Language guides & 7 citation style specs (`gbt7714_numeric`, `ieee_numeric`, `apa7`, `mla9`, `chicago18`, `author_year`, `footnote`).
- `genres/` — Genre playbooks (`journal-conf.md`, `thesis.md`, `review.md`, `proposal.md`).
- `disciplines/` — Unified single source of truth for all 5 disciplines (`stem`, `medical`, `law`, `hss-empirical`, `hss-humanities`) + `hss-guides/`.
- `references/craft/` — On-demand craft booklets; `references/sources/` — ZLab & Yujing lecture references + `ATTRIBUTION.md`.
- `templates/project-init/` — Consolidated `<PROJECT>/.paper/` templates (`meta.json`, `core-facts.md`, `kb-index.md`, `chapter-memory.md`, `voice-profile.md`, `source-pool.md`, `progress.md`, `refs.sample.json`, `lock-terms.sample.txt`).
- `scripts/` — Pure-stdlib Python CLI & modules: unified entrypoint `scripts/rw.py` fronting `kb_init.py`, `thesis_scan.py`, `cite_number.py`, `protected_diff.py`, `verify_literature.py`, `coldread_packet.py`, `run_ab.py`, `scholar_search.py`, `pdf_parser.py`, `check_integrity.py`, plus backward-compat shim `gate.py`.
- `hooks/` — Optional, zero-noise conditional hooks (`hooks/rw_hook.py` via cross-platform polyglot `hooks/run-hook.cmd`): silent exit `0` when no `.paper/meta.json` is present; lightweight `SessionStart` (`startup|clear|compact`) handover banner on Claude Code & Cursor; fast catastrophic-only `PostToolUse` hint on tracked chapter drafts in Claude Code.
- `tests/` — Automated `unittest` suite validating CLI, KB audit, scanners, hooks, and regression invariants.

## Non-Negotiable Invariants

1. **Zero fabrication & KB-first**: Never invent citations, DOIs, statutes, dataset numbers, or statistical tests.
2. **Project isolation**: All manuscript state lives in `<PROJECT>/.paper/` (never leak personal thesis paths, terms, or references into this global skill repository).
3. **No tampering with verification**: Fix the manuscript or supply missing materials when checks fail — never weaken `scripts/rw.py`, `scripts/thesis_scan.py`, `scripts/protected_diff.py`, or `scripts/check_integrity.py`.
4. **Contamination firewall**: Never write audit logs, process prompts, or templates into manuscript body files.

## Common Commands

```bash
# Initialize .paper/ & audit 100% high-signal KB coverage
python3 scripts/rw.py init /path/to/paper-project
python3 scripts/rw.py audit-kb /path/to/paper-project

# Digest local .docx (stdlib) or .pdf files
python3 scripts/rw.py digest /path/to/paper-project/notes.docx

# Unified check (PASS / BLOCKED / DRAFT_ONLY -> .paper/state.json)
python3 scripts/rw.py check /path/to/paper-project --stage all
python3 scripts/rw.py status /path/to/paper-project

# Auto-snapshot before edits & byte-level protected-span diff after edits
python3 scripts/rw.py snapshot /path/to/paper-project/chapters/01-intro.md
python3 scripts/rw.py diff /path/to/paper-project/chapters/01-intro.md

# Verify repository integrity & run full test suite
python3 scripts/rw.py test
```
