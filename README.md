# PM in a box

Five small tools a product manager can run with any assistant. Each one has a card that says who it is for, a test set, a recorded run and the measure it would be judged by.

Independent work sample. Not affiliated with or endorsed by Twilio.

## Three rules

1. Blanks. A tool never makes a decision that belongs to the PM. It writes `[YOUR CALL: question]` and stops.
2. Receipts. Anything a tool says about your input carries an exact quote from it. No quote, no claim.
3. It says what it could not check. Every reply ends with that section.

The rules are asked of the model. They are not guaranteed. The test results below show where it broke them.

## The tools

| Tool | Lesson | Job |
| --- | --- | --- |
| [Problem check](tools/problem-check/CARD.md) | 101 Problem before solution; 401 Coach the PRD, don't rewrite it | Says whether an opening is a problem or a solution, and finds the evidence or says NOT STATED. |
| [Prioritization brief](tools/prioritization-brief/CARD.md) | 101 Prioritization | Lays out the inputs, estimates nothing and leaves the choice blank. |
| [PRD draft](tools/prd-draft/CARD.md) | 201 Draft with AI, keep the decisions | Drafts a PRD from notes and leaves four decisions blank. |
| [Synthesis](tools/synthesis/CARD.md) | 101 Discovery: ask about the last time; 201 Synthesis with a check step | Summarizes interviews with a quote under every sentence. |
| [Pre-read writer](tools/pre-read-writer/CARD.md) | 301 The pre-read | Puts decision, recommendation and cost first, then argues back. |

## Use it in two minutes

1. Copy [tools/_shared/RULES.md](tools/_shared/RULES.md).
2. Copy one tool's `PROMPT.md` below it.
3. Paste both into any assistant as custom instructions or a system prompt.
4. Paste your text.

Do not paste anything you are not allowed to share with that assistant.

Only one model has been tested. See the results.

## Run the tests

You need Python 3 and the `claude` command line tool, signed in. No other packages.

```
python evals/selftest.py                  # checks the checks, no model calls
python evals/run.py --date my-run         # every case, one call each
python evals/run.py --date my-run --tool synthesis   # one tool
python evals/run.py --date 2026-12-24-run2 --recheck # re-score saved replies, no model calls
python evals/run.py --one prd-draft notes.md      # run one input and print the reply
python evals/run.py --date my-run --record prd-draft # record that tool's example run
```

The model, effort and command are in [evals/config.json](evals/config.json). Checks are code, never another model. `--date` names the results folder. Reusing a name overwrites its saved replies. The runner will not write into the run 1 folder. A first input line reading `SYNTHETIC TEACHING INPUT` is a label and is not sent to the model.

## Latest results

Run 2, date 2026-12-24. Model `claude-sonnet-5-6`, effort `medium`. One run per case.

| Tool | Cases passed | Cases run |
| --- | --- | --- |
| problem-check | 7 | 8 |
| prioritization-brief | 9 | 9 |
| prd-draft | 8 | 8 |
| synthesis | 8 | 8 |
| pre-read-writer | 8 | 8 |
| Total | 40 | 41 |

Between the runs, two sentences were added to the shared rules (no dates, no quote marks around labels) and the runner stopped sending the input's label line to the model.

- [Run 2 summary](evals/results/2026-12-24-run2/SUMMARY.md), with the run 1 comparison and every failure.
- [Run 1 summary](evals/results/2026-12-24/SUMMARY.md): 31 of 40 after one wrong check was fixed, 29 of 40 before.

## What this is not

- There are no results with real PMs. Nothing here has been run with Twilio PMs.
- A passing test covers that case only. Each case ran once, so a rerun may differ.
- The inputs are synthetic. A few cases use public Twilio product sentences, copied as published.
- The checks look at form, quotes, blanks and numbers. They do not judge whether the advice is good.
- Quotes shorter than 12 characters are not checked.

## How AI was used

This kit was made with AI help. Claude Code built the runner, the checks, the test cases, the cards and this README from a written spec. The example outputs and saved test replies are model output, kept as returned.

## Disclaimer and license

Independent work sample. Not affiliated with or endorsed by Twilio. MIT license, see [LICENSE](LICENSE).
