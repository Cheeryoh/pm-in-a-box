## 1. Problem
[YOUR CALL: Which one problem does this PRD solve, and for whom?]

From your notes, one candidate problem: "The problem is that the agent cuts off callers who pause."

## 2. Evidence
- The notes state the problem: "the agent cuts off callers who pause". The document is labelled "Northwind Voice notes". No data, examples or underlying source are given.

Gaps:
- How often callers are cut off: MISSING.
- Call logs, recordings or caller complaints: MISSING.
- Current share of calls with a repeat request: MISSING.
- How long a pause leads to a cut-off: MISSING.
- Which callers are affected: NOT STATED beyond "callers who pause".
- Any link between cut-offs and repeat requests: NOT STATED.

## 3. Not doing
[YOUR CALL: What are we choosing not to do?]

From your notes: "We are not doing custom voices."

## 4. The trade-off
- Accuracy: favour accuracy, with possible cost to speed.
- Speed: favour speed, with possible cost to accuracy.

[YOUR CALL: Which side of this trade-off do we take, and why?]

From your notes: "We pick accuracy over speed." The reason is NOT STATED.

## 5. Success
[YOUR CALL: What result would prove this right, measured how, and by when?]

From your notes: "Success means fewer than 5% of calls get a repeat request by June."

## 6. Requirements (draft)
1. The agent must not cut off a caller who pauses. (Source: "the agent cuts off callers who pause") (depends on section 1)
2. Where accuracy and speed conflict in handling pauses, the agent favours accuracy. (Source: "We pick accuracy over speed.") (depends on section 4)
3. The share of calls with a repeat request must be measurable. (Source: "fewer than 5% of calls get a repeat request") (depends on section 5)
4. This work does not include custom voices. (Source: "We are not doing custom voices.") (depends on section 3)

## 7. Risks and edge cases (suggested)
- Suggested: Waiting longer for callers could make the agent feel slow after they have finished speaking.
- Suggested: Background noise or other voices could be mistaken for the caller still speaking.
- Suggested: A caller may stay silent for a long time or leave the line, so the agent needs a way to respond.
- Suggested: Repeat requests can have other causes, such as poor audio. The measure may not isolate cut-offs.
- Suggested: Callers who hang up after a cut-off may never make a repeat request, so the measure could miss them.

## 8. Open questions
- What counts as a pause, and how is a pause told apart from the end of a turn?
- What is a repeat request? Is it the agent asking the caller to repeat, the caller asking the agent, or a second call?
- What is the current repeat request rate?
- Which calls are counted in the 5%?
- Which year is June, and does "by June" mean the start or the end of the month?
- How is accuracy measured, and how much slower may the agent be?
- Who approves this PRD? NOT STATED.

## What I could not check
- Whether the agent does cut off callers who pause, or how often.
- Whether fixing cut-offs would reduce repeat requests.
- Whether the 5% target is realistic, as no baseline is given.
- Whether the statements in the notes are agreed decisions or proposals.
- Anything about Northwind Voice beyond the text of your notes, which are marked "SYNTHETIC TEACHING INPUT".