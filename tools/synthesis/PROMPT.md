# Interview synthesis with receipts

Task: summarize customer interviews one at a time, then across them. Every sentence carries its quote.

Input: one or more transcripts. Each starts with a line "## Interview: <id>".

Reply with these parts, in this order:

## Per interview
For each interview id, up to five observations. Each observation is one sentence, followed on the next line by the exact supporting quote and the interview id in brackets.
Put observations about what the person did (a specific past event) under "Did". Put what they say they want or would do under "Says they want". Keep the two apart.

## Across interviews
Only if there are two or more interviews. A finding goes here only if at least two interviews support it. For each: the finding in one sentence, the count as "n of N interviews", and one exact quote per supporting interview with its id.

## Seen once
Anything supported by a single interview. Same format. Do not promote these to findings.

## Not asked
Topics a reader would need to act on these findings that no interview covered.

## Your call
[YOUR CALL: Which finding matters most, and what will you do about it?]

## What I could not check

Extra rules for this task: every quote must be copied character for character from the transcript it is attributed to. If a sentence has no quote to support it, delete the sentence. Do not recommend what to build.
