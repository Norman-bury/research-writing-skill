---
name: paper-orchestration
description: Use when a research-writing task spans multiple sections, medium-sized revisions, full-paper drafting, or repeated quality failures
---

# Paper Orchestration

This skill controls the workflow around the writing skills. It prevents "one prompt writes the paper" behavior by forcing stage detection, task packets, review gates, and a capability-use audit.

## Hard Gate

For any medium task or full-paper task, do not write manuscript text until these exist or are created:

- `plan/project-overview.md`
- `plan/outline.md`
- `plan/progress.md`
- a task packet for the current section or deliverable
- for full-paper drafting or redrafting, `plan/chapter-architecture.md`

Medium task means any request that affects more than one paragraph, one subsection, one chapter, one figure/table set, or any claim tied to references or experiments.

## Full-Paper Redraft Gate

For a full-paper draft, the controller must first lock the chapter architecture. Do not inherit an old chapter split if the user, target venue, or paper type implies a different structure.

For computer science / engineering SCI papers, use this body structure unless the user or target template explicitly requires otherwise:

1. Introduction, with related work integrated into the motivation and research-gap argument.
2. Methodology.
3. Dataset and Experimental Setting, either standalone or integrated into Methodology/Results when short.
4. Experimental Results and Analysis.
5. Discussion.

Abstract, Conclusion, and References may be generated as supporting files, but they must not hide weak body chapters or inflate the chapter count. A standalone Related Work chapter is only allowed when the target outline explicitly demands it.

Create `plan/chapter-architecture.md` before drafting. It must list the exact required chapter files, target role, minimum body length, owner agent, and whether the chapter may use planning placeholders.

```markdown
## Required chapter files
- chapters/01_Introduction.md | min_chars=4500 | agent=required | placeholders=no
- chapters/02_Methodology.md | min_chars=4500 | agent=required | placeholders=no
```

If this file exists, the quality gate must treat extra or missing chapter files as failures.

## Chapter Ownership & Review Gate (v4)

**正文语义写作由主代理完成，不委派子代理代写。** 子代理仅用于独立冷读、盲评、证据核验（审者≠作者；agent 审≠人工签核）。整稿重 draft 时主代理按章推进，每章独立过门禁与独立审。

控制者须：
- 为每章建任务包（plan/task-packets/），含论证链、证据 ID、最小字数、禁止结构；
- 分节硬门禁：Intro/RW 无 verified 引用阻塞；Method/Results 可带 tracked debt；
- 每章过 make write（thesis_scan 硬闸 + cite_number）+ 独立冷读/四遍审；
- 在 plan/chapter-agent-provenance.md 记录主代理写作 + 独立审者身份 + 三态（PASS/BLOCKED/DRAFT_ONLY）；无 provenance 不接受整稿重 draft。

## Stage Detection

Classify the current work before acting:

| Stage | Trigger | Required next skill |
|---|---|---|
| S0 Scope | topic, target, structure unclear | `brainstorming-research` |
| S1 Evidence | references, Introduction, Related Work | `evidence-driven-writing` + `literature-review` |
| S2 Method | model, algorithm, system, method section | `writing-chapters` with method flow gate |
| S3 Experiments | setup, results, tables, charts | `experiment-results-planning` + `figures-python` |
| S4 Drafting | section text | `writing-chapters` |
| S5 Review | quality, consistency, submission risk | `peer-review` + `verification` |

Record the stage in `plan/progress.md`.

## Task Packet

Before dispatching a section task, create a persistent packet under `plan/task-packets/`. Conversation-only packets are not acceptable for medium or full-paper work because they cannot be audited later.

```markdown
## Task Packet
- Scope:
- Files to read:
- Files allowed to edit:
- Required skills:
- Evidence/data inputs:
- Required artifacts:
- Rejection checks:
- Validation commands:
```

Subagents must receive the task packet, not the entire vague project. If subagents are available, split independent work into literature mapping, method architecture, experiment planning, figure generation, and review. Do not let multiple agents edit the same file.

For chapter-writing packets, add:

- Target chapter file and exclusive owner.
- Required argument chain, in paragraph roles rather than bullet content.
- Minimum prose length.
- Required sources and data artifacts.
- Prohibited structure, especially bullet-like lists, process notes, and old chapter scaffolding.
- Required handoff format: status, file path changed, unresolved evidence/data gaps, and self-review.

## Review Gates

Every medium task needs two reviews before completion:

1. Spec compliance review: did the output match the task packet and required artifacts?
2. Quality review: are claims supported, section logic coherent, and manuscript pollution absent?

If either review fails, fix before moving to the next task.

## Capability-Use Audit

At the end of every medium task, write a short audit in `plan/progress.md`:

```markdown
### Capability-use audit
- Required skills:
- Skills actually used:
- Inputs consumed:
- Inputs not used and why:
- Artifacts produced:
- Verification run:
- Remaining risk:
```

The task is not complete without this audit.

## Common Failures

- Treating user instructions as manuscript content. Convert instructions into structure or edits; never paste them into the body.
- Claiming a section is "done" when it only has headings and placeholders.
- Running style checks while skipping evidence, data, and claim checks.
- Producing tables instead of prose to hide weak argumentation.
- Keeping an old chapter split after the user rejects it. Rebuild the chapter architecture first.
- Letting the controller write a full manuscript sequentially instead of using one independent agent per major chapter.
- Accepting short, enumerative prose because it passes keyword checks. Length, paragraph flow, evidence use, and agent provenance must all be reviewed.
