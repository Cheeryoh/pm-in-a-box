# Pre-read writer

## Who it is for
A PM sending a document ahead of a meeting where a decision is needed.

## The job
Put the decision, recommendation and cost in three lines, reorder the rest as evidence, then argue back by role.

## When not to use it
When the meeting is not for a decision. When the draft holds material you should not paste into an assistant.

## What you give it
Your draft. You can end it with a list headed `In the room:`.

## What you get back
Three first lines, the evidence in order, one likely objection per role and what it could not check.

## What it will not do
It will not supply a missing decision, decider, date, recommendation or cost. Each one stays blank.

## Limit
The tests do not check that every paragraph of your draft is kept, so compare the evidence list with your draft.

## Feedback loop
Planned, not running yet. In a pilot, a PM flags a wrong reply. The tool's owner checks it, removes anything sensitive and adds it to the test set. So the test set grows from real failures.

## Adoption target
Measure: PMs who sent a pre-read built with it for a real decision in a given month.

No target yet, because no baseline exists. Plan: in a four-week pilot, count the eligible PMs who use it on real work and those who come back a second time. Set the target with the product lead after the pilot. Ask the PMs who did not come back why, before widening access.

## Baseline to capture first
- Current performance on each chosen measure, before launch. Published practice (AWS guidance, DORA). Use the same definition before and after.
- Decision latency (decision requested to decision made). SUGGESTION ONLY: no published source found. DACI supplies a due date but no metric.

## Lesson it belongs to
301 The pre-read.

Prompt: [PROMPT.md](PROMPT.md). Shared rules: [RULES.md](../_shared/RULES.md). Tests: [cases.jsonl](tests/cases.jsonl). Recorded run: [input](examples/input.md), [output](examples/output.md), [run record](examples/run.json).
