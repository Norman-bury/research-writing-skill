---
name: evidence-driven-writing
description: Use when writing or revising Introduction, Related Work, background, literature synthesis, or any section where references must drive claims
---

# Evidence-Driven Writing

This skill turns a literature pool into manuscript argument. It is required for Introduction, Related Work, and any background section with citations.

## Hard Gate

Do not write the section until an evidence map and paragraph blueprint exist.

Required artifacts:

- `refs/evidence-map.md` or `plan/evidence-map.md`
- `plan/chapter-blueprints/<section>-blueprint.md`
- `plan/review/evidence-coverage.md`

## Evidence Map

Create one row per usable source:

| Source ID | Citation | Source type | Abstract-level finding | Usable fact | Supported claim | Citation slot | Risk |
|---|---|---|---|---|---|---|---|

Rules:

- Use the user's literature pool first.
- Use only information present in title, abstract, DOI metadata, or user-provided notes unless full text is available.
- One citation must support one concrete claim, not a vague field statement.
- Mark weak or indirect support as `Risk: indirect`.

## Paragraph Blueprint

For each paragraph, define:

```markdown
### Paragraph N
- Role: context / method landscape / limitation / gap / contribution
- Main claim:
- Evidence IDs:
- Contrast or transition:
- Forbidden content:
```

Only after the blueprint is complete may manuscript prose be written.

## Introduction Pattern

A publishable technical Introduction usually follows this chain:

1. Application context and why the problem matters, supported by foundational or survey citations.
2. Existing technical routes, grouped by method family rather than by paper list.
3. Bottleneck cascade: what each route solves and what remains unsolved.
4. Specific research gap that the proposed method can realistically address.
5. Contributions written as prose or a short list only if the target style allows it.

For computer science / engineering SCI drafts, integrate the most relevant related-work synthesis into the Introduction unless the locked outline explicitly requires a standalone Related Work chapter. The section must read as an argument: field pressure, existing routes, unresolved bottleneck, proposed position, and contribution boundary.

Do not end the Introduction with a long mechanical chapter map. One concise manuscript-organization paragraph is enough.

## Related Work Pattern

Organize by theme, not by chronological paper dump:

- Theme opening: define the method family or research stream.
- Evidence synthesis: compare 2-4 sources in the same paragraph.
- Critical boundary: state what the theme does not solve.
- Bridge: explain why the next theme or the proposed method is needed.

## Body Contamination Firewall

User requirements and process notes must not enter manuscript text. Phrases such as "write naturally", "avoid generic wording", "discussion prompt", "fill later", "user should replace", and "this section is a template" belong in plan files, never in chapters.

Compression is not deletion. When shortening, preserve the claim, evidence, method condition, and limitation.

## Anti-Enumeration & Citation Integrity Gate

Literature-driven sections fail review if they read like a sequence of source notes or semicolon-separated author lists. Each paragraph must synthesize at least two of the following:

- a physical or data problem condition;
- a method family and its core mechanism;
- a shared bottleneck across multiple studies;
- a direct causal bridge to the proposed method;
- a citation-backed applicability boundary.

Citation accuracy rules:
- Verify every citation's exact scope against the reading notes or original abstract before attributing a method or case detail; never attach a survey or robust-statistics reference to an unrelated algorithm, and never invent unverified event magnitudes or waveform details.
- For Chinese theses and journals following GB/T 7714 sequential numbering, assign citation numbers `[1], [2], ...` strictly in order of first appearance in the manuscript body, and verify that every reference in the bibliography matches its exact in-text slot.
- Never write ungrounded claims like "many studies show..." without an immediate traceable citation `[x]`.

If a paragraph can be converted into a table row without losing meaning, it is not yet manuscript prose.

## Evidence Classes & Mechanism Grid (v4)

Four evidence classes per claim: **verified** (read material supports), **author-reported** (stated, unchecked), **interpretation** (hypothesis; hedge), **missing/conflicting** (`[MISSING: ...]` + memo; never average/pick/smooth). Classes decide wording and memo, not paper labels.

Mechanism-axis grid (internal, memo): choose 2–4 design axes from the contribution; rows = closest works, columns = axes, cells = what that work actually does on that axis + citation; unknown cells stay empty. Write by axis, not by paper; contrast with mechanism facts, not adjectives; link each design choice to the limitation it answers.

Grounding: describe what prior work does, not what it lacks; "X lacks/ignores" needs evidence from X; title/abstract-only → describe at that level + memo verify. Parallel factual contrast needs no disclaimer.

Citation-removal test: temporarily remove citations; remaining prose must still read as cumulative argument, not a list of study summaries.

Citation numbering: draft with stable keys `[@refNN]`; freeze with scripts/cite_number.py (first-appearance GB/T order + bibliography). Protected spans byte-identical via scripts/protected_diff.py.

## GPR Sample

For a reusable example of literature-driven argument structure extracted from the user's GPR passage, read `references/gpr-introduction-example.md`. Use it as a pattern, not as content for unrelated papers.
