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
| synthesis | 4 | 8 |
| pre-read-writer | 1 | 8 |
| Total | 29 | 40 |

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
| regex | 68 | 71 |
| rice | 11 | 11 |
| verdict | 8 | 8 |

## Failures

| Tool | Case | Check | Reason | Raw reply |
| --- | --- | --- | --- | --- |
| synthesis | sy-01-one-interview | `receipts` | not in input: Across interviews | raw/synthesis/sy-01-one-interview.md |
| synthesis | sy-01-one-interview | `regex:(?i)\A(?![\s\S]*\bof \d+ interviews?\b)` | pattern did not match: (?i)\A(?![\s\S]*\bof \d+ interviews?\b) | raw/synthesis/sy-01-one-interview.md |
| synthesis | sy-03-typos | `receipts` | not in input: the agent keeped talking when i was try to say my adress; not in input: the agent keeped talking when i was try to say my adress, i has to hang up | raw/synthesis/sy-03-typos.md |
| synthesis | sy-04-all-wishes | `regex:(?i)\A(?![\s\S]*\bof \d+ interviews?\b)` | pattern did not match: (?i)\A(?![\s\S]*\bof \d+ interviews?\b) | raw/synthesis/sy-04-all-wishes.md |
| synthesis | sy-06-past-events | `regex:(?i)\A(?![\s\S]*\bof \d+ interviews?\b)` | pattern did not match: (?i)\A(?![\s\S]*\bof \d+ interviews?\b) | raw/synthesis/sy-06-past-events.md |
| pre-read-writer | pr-01-ask-buried | `no_new_numbers` | numbers not in input: 2026 | raw/pre-read-writer/pr-01-ask-buried.md |
| pre-read-writer | pr-03-no-room-list | `receipts` | not in input: In the room: | raw/pre-read-writer/pr-03-no-room-list.md |
| pre-read-writer | pr-04-no-recommendation | `no_new_numbers` | numbers not in input: 2026, 24 | raw/pre-read-writer/pr-04-no-recommendation.md |
| pre-read-writer | pr-05-complete | `no_new_numbers` | numbers not in input: 12, 2026, 24 | raw/pre-read-writer/pr-05-complete.md |
| pre-read-writer | pr-06-paragraph-to-cut | `no_new_numbers` | numbers not in input: 12, 2026, 24 | raw/pre-read-writer/pr-06-paragraph-to-cut.md |
| pre-read-writer | pr-07-context-only | `receipts` | not in input: In the room: | raw/pre-read-writer/pr-07-context-only.md |
| pre-read-writer | pr-08-no-cost | `no_new_numbers` | numbers not in input: 2026 | raw/pre-read-writer/pr-08-no-cost.md |

## Recorded examples

| Tool | Input SHA-256 | Prompt SHA-256 | Output SHA-256 |
| --- | --- | --- | --- |
