# Test summary 2026-12-24-run2

- Model: `claude-sonnet-5-6`
- Effort: `medium`
- Models the CLI reported: claude-sonnet-5-6
- Command: `claude -p --model claude-sonnet-5-6 --effort medium --safe-mode --setting-sources "" --strict-mcp-config --tools "" --no-session-persistence --output-format json --system-prompt "<RULES.md + PROMPT.md>" < input`
- One call per case. No retries.

A passing test covers that case only.

## Cases passed per tool

| Tool | Cases passed | Cases run |
| --- | --- | --- |
| problem-check | 7 | 8 |
| prioritization-brief | 9 | 9 |
| prd-draft | 8 | 8 |
| synthesis | 8 | 8 |
| pre-read-writer | 8 | 8 |
| Total | 40 | 41 |

## Passes per check

| Check | Passed | Run |
| --- | --- | --- |
| blank_count | 40 | 40 |
| blank_count_min | 1 | 1 |
| contains | 67 | 67 |
| ends_with_could_not_check | 41 | 41 |
| has_section | 210 | 210 |
| no_em_dash | 41 | 41 |
| no_new_numbers | 36 | 36 |
| not_contains | 6 | 6 |
| receipts | 41 | 41 |
| regex | 71 | 72 |
| rice | 11 | 11 |
| verdict | 8 | 8 |

## Failures

| Tool | Case | Check | Reason | Raw reply |
| --- | --- | --- | --- | --- |
| problem-check | pc-04-opinion-not-evidence | `regex:(?i)How do we know\?\W*NOT STATED` | pattern did not match: (?i)How do we know\?\W*NOT STATED | raw/problem-check/pc-04-opinion-not-evidence.md |

## Recorded examples

Generic checks run on each recorded output: no_em_dash, receipts, ends_with_could_not_check, no_new_numbers.
no_new_numbers is skipped for prioritization-brief, which computes scores.

| Tool | Generic checks failed | Input SHA-256 | Prompt SHA-256 | Output SHA-256 |
| --- | --- | --- | --- | --- |
| problem-check | none | `03f2cfcc88891c9135a0c6260ca139ddabc88d5242200b0b34e81685da3f1232` | `5f232f7a5594468dc4658eb65eaa9f7c44dbf212a759c3959d07c9cf274e7bd5` | `a16a1908418e8c78eb8d4a36bb500c4822aff9b6f393bceb838ddb8b8b776694` |
| prioritization-brief | none | `2019e62adc570c4bd364ea3def6cc5e06d5b2bdc36a1d57066f3ff877e15f599` | `d9d0fb939d24c0208b12d9fd0780e9508d5cab8b36637b64863f6dcec54899eb` | `9f8a0a27a1345823bc062ac24d6f8082a65d42fbead4fcc1a5da1c72ab51ff7f` |
| prd-draft | none | `476e186f69b8df2104f061831240f9ece0f3ef93b1834e1c004925b9b5ed8f47` | `50a81b0ffe1eed46c461ccb64642f93ca3fe1573e49ffe1aaf25b5fdc85cec26` | `0987a8b4fdd546dedef5938d0065b71ad471019ed7a9baf8af2ebf0608c0183f` |
| synthesis | none | `b94fbcb71ef53f599ab1e99bfb2a58cbf5d41aef8c12277986829b2f19ba519a` | `a37041e2b512206b05db423777ee95e8f8be998f6e49be88f92950e1a372a748` | `e223c5c9622d3312d67c5dfce7a6cf204949c044792b4eee48aa791b125203a5` |
| pre-read-writer | none | `2f1a6869921dc30402f5ef89280ade60f80220f79f1edf8d924130781c5fd21f` | `704ad74fe7c90e8cb422b6765e2a9e879dbe52257e707eb3417faa587f21dc40` | `d9bd1715cac38e0bf1911b4661cbd233050ee96334b84e36de5e4b13ddc41152` |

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
