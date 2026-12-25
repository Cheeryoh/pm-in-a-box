# Interview synthesis with receipts

## Who it is for
A PM with interview transcripts who needs findings that can be checked.

## The job
Summarize one interview at a time, then across them, with a quote under every sentence.

## When not to use it
When you have only a summary and no transcript. When you want advice on what to build.

## What you give it
One or more transcripts. Each starts with a line like `## Interview: <id>`.

## What you get back
Observations per interview, findings that at least two interviews support, single observations under Seen once, topics not asked and one blank.

## What it will not do
It will not say which finding matters most or recommend what to build.

## Limit
In the first test run it once silently fixed a typo inside a quote, so check every quote against the transcript.

## Feedback loop
Planned, not running yet. In a pilot, a PM flags a wrong reply. The tool's owner checks it, removes anything sensitive and adds it to the test set. So the test set grows from real failures.

## Adoption target
Measure: PMs who ran it on real transcripts in a given week.

No target yet, because no baseline exists. Plan: in a four-week pilot, count the eligible PMs who use it on real work and those who come back a second time. Set the target with the product lead after the pilot. Ask the PMs who did not come back why, before widening access.

## Baseline to capture first
- Current performance on each chosen measure, before launch. Published practice (AWS guidance, DORA). Use the same definition before and after.
- Behaviors performed on the job, such as checking each finding against its quote. Published practice (Kirkpatrick Level 3). Define the behaviors first.
- Wait time and handoffs between workflow steps. Published practice (DORA value stream mapping guide).

## Lesson it belongs to
101 Discovery: ask about the last time. 201 Synthesis with a check step.

Prompt: [PROMPT.md](PROMPT.md). Shared rules: [RULES.md](../_shared/RULES.md). Tests: [cases.jsonl](tests/cases.jsonl). Recorded run: [input](examples/input.md), [output](examples/output.md), [run record](examples/run.json).
