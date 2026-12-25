# PRD draft with blanks

## Who it is for
A PM with rough notes who needs a first PRD draft.

## The job
Draft a PRD from the notes and leave the four decisions blank.

## When not to use it
When you have no notes about a user or a problem. When the four decisions should be made for you.

## What you give it
Your notes, in any shape.

## What you get back
Eight sections: problem, evidence, not doing, trade-off, success, draft requirements, suggested risks and open questions.

## What it will not do
It will not fill four blanks: which problem, what not to do, which side of the trade-off and what counts as success. It does this even when your notes seem to answer them.

## Limit
Thin notes give a thin draft, and the suggested risks go beyond your notes, so you must judge each one.

## Feedback loop
When a PM marks a reply wrong, that reply becomes a new test case. So the test set grows from real failures.

## Adoption target
Measure: PMs who took a draft from it into a real review in a given week.

A target is set only after a baseline exists. No baseline exists yet.

## Baseline to capture first
- Current performance on each chosen measure, before launch. Published practice (AWS guidance, DORA). Use the same definition before and after.
- Time to first PRD draft. SUGGESTION ONLY: no published source found. It is easy to game, and a fast AI draft may need more review.
- Review cycles per PRD until approval. SUGGESTION ONLY: no published source found for PRDs. Pair it with a quality rubric.
- Rework after build start caused by unclear requirements. SUGGESTION ONLY: no published source found. It balances speed measures.

## Lesson it belongs to
201 Draft with AI, keep the decisions.

Prompt: [PROMPT.md](PROMPT.md). Shared rules: [RULES.md](../_shared/RULES.md). Tests: [cases.jsonl](tests/cases.jsonl). Recorded run: [input](examples/input.md), [output](examples/output.md), [run record](examples/run.json).
