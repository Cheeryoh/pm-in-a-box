## The table

| Item | Reach | Impact | Confidence | Effort | Evidence |
|---|---|---|---|---|---|
| Single sign-on | 100 accounts | 1 | 80% | 4 person-months | "confidence 80% based on 6 sales notes" |
| Audit log | 500 accounts | 2 | 80% | 2 person-months | "confidence 80% based on 9 tickets" |

## Score

- Single sign-on: 100 x 1 x 0.80 / 4 = 20
- Audit log: 500 x 2 x 0.80 / 2 = 400

A score is an aid, not a rule.

The audit log scores higher, but your input says single sign-on must ship first. See the dependencies section.

## What would change the order

1. **Whether the dependency is fixed.** This affects the order more than the scores do. Ask engineering whether any useful version of the audit log could ship without recording the signed-in user, or could record the user another way.
2. **What the 6 sales notes and 9 tickets actually say.** Both items have 80% confidence, but the sources differ. Read them and check how many distinct accounts they cover and whether they ask for this item.
3. **What the impact values 1 and 2 mean.** The scale is NOT STATED. Write down the scale and check both items against it with the same test.

## Dependencies and must-do items

"Single sign-on must ship before the audit log, because the audit log records the signed-in user."

## Your call

[YOUR CALL: Which item goes first?]
Your input says: "Single sign-on must ship before the audit log, because the audit log records the signed-in user."

[YOUR CALL: What is the one reason you would defend in a review?]
Nothing in your input.

[YOUR CALL: What are you saying no to, and who needs to hear it from you?]
Nothing in your input.

## What I could not check

- Whether the reach, impact, confidence and effort values are accurate.
- The content of the sales notes and tickets.
- Whether the dependency is technically true.
- Whether the two reach figures count the same accounts, or cover the same time period.
- Who estimated effort, and how.
- Your input is labelled "SYNTHETIC TEACHING INPUT", so I have not treated it as verified real data.