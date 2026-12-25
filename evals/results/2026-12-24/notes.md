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
