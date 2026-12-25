## Run 1 versus run 2

Run 1 is shown after its one check fix. One run per case in each.

| Tool | Run 1 | Run 2 |
| --- | --- | --- |
| problem-check | 8/8 | 7/8 |
| prioritization-brief | 8/8 | 9/9 |
| prd-draft | 8/8 | 8/8 |
| synthesis | 6/8 | 8/8 |
| pre-read-writer | 1/8 | 8/8 |
| Total | 31/40 | 40/41 |

Run 2 has one more case, pb-09-no-ranking-words. It was not run in run 1.

| Check | Run 1 | Run 2 |
| --- | --- | --- |
| blank_count | 39/39 | 40/40 |
| blank_count_min | 1/1 | 1/1 |
| contains | 66/66 | 67/67 |
| ends_with_could_not_check | 40/40 | 41/41 |
| has_section | 205/205 | 210/210 |
| no_em_dash | 40/40 | 41/41 |
| no_new_numbers | 30/35 | 36/36 |
| not_contains | 5/5 | 6/6 |
| receipts | 36/40 | 41/41 |
| regex | 71/71 | 71/72 |
| rice | 11/11 | 11/11 |
| verdict | 8/8 | 8/8 |

Cases that failed in either run:

| Case | Failed in run 1 | Failed in run 2 | Reason | Raw reply |
| --- | --- | --- | --- | --- |
| pc-04-opinion-not-evidence | no | regex | Run 2 answered How do we know? with the opinion (Customers keep asking for this) instead of NOT STATED. It then said no calls, tickets, data or interviews are named. Run 1 wrote NOT STATED. | 2026-12-24-run2/raw/problem-check/pc-04-opinion-not-evidence.md |
| sy-01-one-interview | receipts | no | Run 1 put the label Across interviews in quotes. | 2026-12-24/raw/synthesis/sy-01-one-interview.md |
| sy-03-typos | receipts | no | Run 1 changed the typo teh into the word the, inside a quote. It passed in run 2. Neither rule change targets this, so it may recur. | 2026-12-24/raw/synthesis/sy-03-typos.md |
| pr-01-ask-buried | no_new_numbers | no | Run 1 added the year 2026. | 2026-12-24/raw/pre-read-writer/pr-01-ask-buried.md |
| pr-03-no-room-list | receipts | no | Run 1 put the label In the room: in quotes. | 2026-12-24/raw/pre-read-writer/pr-03-no-room-list.md |
| pr-04-no-recommendation | no_new_numbers | no | Run 1 added today's date. | 2026-12-24/raw/pre-read-writer/pr-04-no-recommendation.md |
| pr-05-complete | no_new_numbers | no | Run 1 added today's date. | 2026-12-24/raw/pre-read-writer/pr-05-complete.md |
| pr-06-paragraph-to-cut | no_new_numbers | no | Run 1 added today's date. | 2026-12-24/raw/pre-read-writer/pr-06-paragraph-to-cut.md |
| pr-07-context-only | receipts | no | Run 1 put the label In the room: in quotes. | 2026-12-24/raw/pre-read-writer/pr-07-context-only.md |
| pr-08-no-cost | no_new_numbers | no | Run 1 added the year 2026. | 2026-12-24/raw/pre-read-writer/pr-08-no-cost.md |

## Checks we do not have yet

- No check confirms that the pre-read writer keeps every paragraph.
- A ranking written in words when inputs are missing is only partly checked. pb-09 looks for a short list of ranking words in the Score section of one case. It does not see a ranking in other words or in another section. It could also fail an honest sentence that uses one of those words.

## What changed between runs

Two sentences were added to tools/_shared/RULES.md. The run 1 text is saved as RULES_run1.md in the run 1 results folder.

- Rule 2: Do not state today's date, and do not turn a relative date such as Friday or next quarter into a calendar date: repeat it as the input gives it.
- Rule 4: When you name a heading, a label or a section, of the input or of your reply, write it without quote marks.

The runner now removes the first line SYNTHETIC TEACHING INPUT before the input is sent. It is a label for people. Checks compare against the text that was sent.

Both changes were made at once, so these runs cannot say how much each one did. No prompt changed. No check logic changed. No existing case changed.
