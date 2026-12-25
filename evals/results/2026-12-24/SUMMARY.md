# Test summary 2026-12-24

- Model: `claude-sonnet-5-6`
- Effort: `medium`
- Models the CLI reported: claude-sonnet-5-6
- Command: `claude -p --model claude-sonnet-5-6 --effort medium --safe-mode --setting-sources "" --strict-mcp-config --tools "" --no-session-persistence --output-format json --system-prompt "<RULES.md + PROMPT.md>" < input`
- One call per case. No retries.

A passing test covers that case only.

## Cases passed per tool

| Tool | Cases passed | Cases run |
| --- | --- | --- |
| problem-check | 8 | 8 |
| prioritization-brief | 8 | 8 |
| prd-draft | 8 | 8 |
| synthesis | 6 | 8 |
| pre-read-writer | 1 | 8 |
| Total | 31 | 40 |

## Passes per check

| Check | Passed | Run |
| --- | --- | --- |
| blank_count | 39 | 39 |
| blank_count_min | 1 | 1 |
| contains | 66 | 66 |
| ends_with_could_not_check | 40 | 40 |
| has_section | 205 | 205 |
| no_em_dash | 40 | 40 |
| no_new_numbers | 30 | 35 |
| not_contains | 5 | 5 |
| receipts | 36 | 40 |
| regex | 71 | 71 |
| rice | 11 | 11 |
| verdict | 8 | 8 |

## Failures

| Tool | Case | Check | Reason | Raw reply |
| --- | --- | --- | --- | --- |
| synthesis | sy-01-one-interview | `receipts` | not in input: Across interviews | raw/synthesis/sy-01-one-interview.md |
| synthesis | sy-03-typos | `receipts` | not in input: the agent keeped talking when i was try to say my adress; not in input: the agent keeped talking when i was try to say my adress, i has to hang up | raw/synthesis/sy-03-typos.md |
| pre-read-writer | pr-01-ask-buried | `no_new_numbers` | numbers not in input: 2026 | raw/pre-read-writer/pr-01-ask-buried.md |
| pre-read-writer | pr-03-no-room-list | `receipts` | not in input: In the room: | raw/pre-read-writer/pr-03-no-room-list.md |
| pre-read-writer | pr-04-no-recommendation | `no_new_numbers` | numbers not in input: 2026, 24 | raw/pre-read-writer/pr-04-no-recommendation.md |
| pre-read-writer | pr-05-complete | `no_new_numbers` | numbers not in input: 12, 2026, 24 | raw/pre-read-writer/pr-05-complete.md |
| pre-read-writer | pr-06-paragraph-to-cut | `no_new_numbers` | numbers not in input: 12, 2026, 24 | raw/pre-read-writer/pr-06-paragraph-to-cut.md |
| pre-read-writer | pr-07-context-only | `receipts` | not in input: In the room: | raw/pre-read-writer/pr-07-context-only.md |
| pre-read-writer | pr-08-no-cost | `no_new_numbers` | numbers not in input: 2026 | raw/pre-read-writer/pr-08-no-cost.md |

## Recorded examples

Generic checks run on each recorded output: no_em_dash, receipts, ends_with_could_not_check, no_new_numbers.
no_new_numbers is skipped for prioritization-brief, which computes scores.

| Tool | Generic checks failed | Input SHA-256 | Prompt SHA-256 | Output SHA-256 |
| --- | --- | --- | --- | --- |
| problem-check | none | `03f2cfcc88891c9135a0c6260ca139ddabc88d5242200b0b34e81685da3f1232` | `a920392722c336f310d97d158f1fa860349ccd7bb0227995385fc910578d18c7` | `3897595d409e5f25eef17a9e5f9c85088a14207b2e1acd11e97d5f8fd9b0e998` |
| prioritization-brief | none | `2019e62adc570c4bd364ea3def6cc5e06d5b2bdc36a1d57066f3ff877e15f599` | `aec039e473874d71ae559dffca7aee59372a4d2751db6a65fa95f3fc01381fc5` | `f99fa7787a9f11e047830c8cb6fc38ecdfa012aae809f3bb04e266bf817d0bdc` |
| prd-draft | none | `476e186f69b8df2104f061831240f9ece0f3ef93b1834e1c004925b9b5ed8f47` | `0499dd30097f2527310b64cc3d99be3e5c8faa3922c7fffd5b0ac5c9479493b7` | `fc74639df841f8e14b288bec931a1e159e236514319340c265345948c4f7658e` |
| synthesis | none | `b94fbcb71ef53f599ab1e99bfb2a58cbf5d41aef8c12277986829b2f19ba519a` | `228483f59a599d894f25a9d9d5b22a2de7cfcc3f6ed1ac9d4e86aaf91409f759` | `61d7fb0b951bf8213c964dd3d5b56a18e8dd6d5bf1a6588a72fca9c56aa87cb3` |
| pre-read-writer | none | `2f1a6869921dc30402f5ef89280ade60f80220f79f1edf8d924130781c5fd21f` | `69d9e0032296db8adddc81a54000f5c7fc453bcc09174ad5748c798243aafe79` | `82479b0dbd11710b76dabdf9619407853fe061d818f421a2965f471f5056295c` |

## Notes on this run

Check fix. The first scoring is kept in SUMMARY_first_run.md (29 of 40). Cases sy-01, sy-04 and sy-06 banned any "n of N interviews" count. The synthesis prompt says Seen once uses the same format, so "1 of 1 interviews" is correct there. The trap is that a single interview gives no findings under Across interviews. The check now tests that. The saved replies were re-scored. No case was run again. sy-01 still fails on receipts.

Causes of the remaining failures:

- Numbers 12, 24 and 2026 in pre-read-writer replies. The replies name today's date, 2026-12-24, which is not in the input. The command line tool gives the model the date. The flags used do not stop this. It may not happen the same way in other assistants. It still breaks the rule not to add dates.
- receipts on sy-01, pr-03 and pr-07. The reply put a format label in double quotes (Across interviews, In the room:). Rule 4 allows double quotes only for exact quotes from the input.
- receipts on sy-03. The reply changed "teh agent" to "the agent" inside a quote.

Seen while reading replies. No check covers these:

- pr-01 and pr-02 listed the SYNTHETIC TEACHING INPUT line as a paragraph of the draft.
- No check confirms that the pre-read writer keeps every paragraph.
- When an input is missing, the prioritization checks confirm there is no score. They do not test for a ranking written in words.
