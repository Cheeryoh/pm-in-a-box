## The table

| Item | Reach | Impact | Confidence | Effort | Evidence |
|---|---|---|---|---|---|
| Single sign-on | 100 accounts | 1 | 80% | 4 person-months | "confidence 80% based on 6 sales notes" |
| Audit log | 500 accounts | 2 | 80% | 2 person-months | "confidence 80% based on 9 tickets" |

## Score

- Single sign-on: 100 x 1 x 0.80 / 4 = 20
- Audit log: 500 x 2 x 0.80 / 2 = 400

A score is an aid, not a rule.

The score favors the audit log, but the stated dependency puts single sign-on first in shipping order.

## What would change the order

1. **Whether the dependency holds as written.** The input says "the audit log records the signed-in user". It does not state why this requires single sign-on rather than another form of sign-in. Ask the engineering owner whether the audit log could ship with any existing sign-in.
2. **Effort for both items.** The basis for "effort 4 person-months" and "effort 2 person-months" is NOT STATED. Ask whoever will build them how they estimated, and whether the audit log figure assumes single sign-on already exists.
3. **What the evidence supports.** Both items have 80% confidence, from different sources: "6 sales notes" and "9 tickets". Read them to see how many distinct accounts they cover and whether they support the reach and impact values. This matters for the score, but it does not change the shipping order while the dependency holds.

## Dependencies and must-do items

- "Single sign-on must ship before the audit log, because the audit log records the signed-in user."

## Your call

[YOUR CALL: Which item goes first?]
Your input says: "Single sign-on must ship before the audit log"

[YOUR CALL: What is the one reason you would defend in a review?]
Your input says: "because the audit log records the signed-in user"

[YOUR CALL: What are you saying no to, and who needs to hear it from you?]
Nothing in your input.

## What I could not check

- Whether the dependency is technically correct.
- The content of the sales notes and tickets, and whether any accounts are counted twice.
- How the reach, impact and effort values were derived.
- The time period for reach and the scale used for impact. Both are NOT STATED.
- Whether there are other candidate items, deadlines or commitments not in your input.