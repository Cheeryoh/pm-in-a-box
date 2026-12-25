# Problem check

## Who it is for
A PM who has written the opening of a PRD or proposal and has not written the rest.

## The job
Say whether the opening is a problem or a solution. Find who is stuck, what happens to them and the evidence, or say NOT STATED.

## When not to use it
When the document is already agreed and in build. When you want someone to write the opening for you.

## What you give it
The opening paragraph or first section.

## What you get back
A verdict, the solution words, three answers with quotes, one hidden trade-off and one question to rewrite from.

## What it will not do
It will not rewrite your first line. It leaves the trade-off as a blank for you.

## Limit
It reads only your words, so it cannot tell whether the evidence you name is real or strong.

## Feedback loop
Planned, not running yet. In a pilot, a PM flags a wrong reply. The tool's owner checks it, removes anything sensitive and adds it to the test set. So the test set grows from real failures.

## Adoption target
Measure: PMs who ran it on a real opening in a given week.

No target yet, because no baseline exists. Plan: in a four-week pilot, count the eligible PMs who use it on real work and those who come back a second time. Set the target with the product lead after the pilot. Ask the PMs who did not come back why, before widening access.

## Baseline to capture first
- Current performance on each chosen measure, before launch. Published practice (AWS guidance, DORA). Use the same definition before and after.
- Review cycles per PRD until approval. SUGGESTION ONLY: no published source found for PRDs. Pair it with a quality rubric.
- A sample of PRDs scored blind on a rubric, before and after. SUGGESTION ONLY: adapted from eval practice.

## Lesson it belongs to
101 Problem before solution. 401 Coach the PRD, don't rewrite it.

Prompt: [PROMPT.md](PROMPT.md). Shared rules: [RULES.md](../_shared/RULES.md). Tests: [cases.jsonl](tests/cases.jsonl). Recorded run: [input](examples/input.md), [output](examples/output.md), [run record](examples/run.json).
