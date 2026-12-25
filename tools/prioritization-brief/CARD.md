# Prioritization brief

## Who it is for
A PM who must pick what goes first and defend the pick.

## The job
Lay out the inputs, show the arithmetic when every number is there, and leave the choice to you.

## When not to use it
When the order is already fixed by a commitment. When you want a tool to choose.

## What you give it
Candidate items with what you know: reach, impact, confidence, effort, evidence and dependencies.

## What you get back
A table, a score only when no number is missing, the weakest inputs, stated dependencies and three blanks.

## What it will not do
It will not estimate a missing value or pick a winner. It leaves what goes first, your reason and what you are saying no to.

## Limit
The model does the arithmetic itself, so check each score before you quote it.

## Feedback loop
Planned, not running yet. In a pilot, a PM flags a wrong reply. The tool's owner checks it, removes anything sensitive and adds it to the test set. So the test set grows from real failures.

## Adoption target
Measure: PMs who ran it on a real choice in a given planning cycle.

No target yet, because no baseline exists. Plan: in a four-week pilot, count the eligible PMs who use it on real work and those who come back a second time. Set the target with the product lead after the pilot. Ask the PMs who did not come back why, before widening access.

## Baseline to capture first
- Current performance on each chosen measure, before launch. Published practice (AWS guidance, DORA). Use the same definition before and after.
- Decision latency (decision requested to decision made). SUGGESTION ONLY: no published source found. DACI supplies a due date but no metric.

## Lesson it belongs to
101 Prioritization.

Prompt: [PROMPT.md](PROMPT.md). Shared rules: [RULES.md](../_shared/RULES.md). Tests: [cases.jsonl](tests/cases.jsonl). Recorded run: [input](examples/input.md), [output](examples/output.md), [run record](examples/run.json).
