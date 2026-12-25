# PRD draft: Northwind Voice

## 1. Problem
[YOUR CALL: Which one problem does this PRD solve, and for whom?]

From your notes, one candidate problem:
- "Clinic staff say the agent talks over elderly callers."

Related request: "They want a way to slow it down."
Related concern: "Some worry calls will feel long."

## 2. Evidence
- Report that the agent talks over callers. Source: clinic staff. "Clinic staff say the agent talks over elderly callers."

Gaps:
- How often it happens: NOT STATED
- How many staff or clinics report it: NOT STATED
- Call recordings or transcripts: MISSING
- Feedback direct from elderly callers: MISSING
- Effect on call outcomes: NOT STATED
- Current speaking speed, pause handling and call length: NOT STATED

## 3. Not doing
[YOUR CALL: What are we choosing not to do?]

From your notes: Nothing in your input.

## 4. The trade-off
- Slowing down: "They want a way to slow it down."
- Call length: "Some worry calls will feel long."

[YOUR CALL: Which side of this trade-off do we take, and why?]

From your notes: "They want a way to slow it down. Some worry calls will feel long."

## 5. Success
[YOUR CALL: What result would prove this right, measured how, and by when?]

From your notes: Nothing in your input.

## 6. Requirements (draft)
1. There is a way to slow the agent down. ("They want a way to slow it down") (depends on section 1) (depends on section 4)
2. The agent does not talk over elderly callers. ("the agent talks over elderly callers") (depends on section 1) (depends on section 5)

## 7. Risks and edge cases (suggested)
- Suggested: Speaking speed may not be the cause. The agent may be starting its turn while the caller is pausing, so slower speech alone might not fix it.
- Suggested: A slower setting applied to every call could affect callers who do not need it.
- Suggested: The agent may not reliably tell who is elderly, so automatic detection could apply the wrong setting.
- Suggested: Longer pauses could lead callers to think the call has dropped.
- Suggested: A caller may need the agent to stop when they interrupt, even at a slower speed.

## 8. Open questions
- Does talking over mean speaking too fast, cutting in during pauses, or not stopping when interrupted?
- Who does "They" refer to in the request to slow it down?
- Who would control the slowing: clinic staff, the caller, or the agent?
- Would it apply per call, per caller or per clinic?
- Who are the "Some" who worry about length, and how long is too long?

## What I could not check
- Whether the agent actually talks over elderly callers. The notes only report what clinic staff say.
- What causes it.
- Whether slowing the agent down would fix it.
- Whether calls would get longer, or feel longer to callers.
- What Northwind Voice can currently adjust.
- The input is labelled "SYNTHETIC TEACHING INPUT", so it may not describe real users or a real product.