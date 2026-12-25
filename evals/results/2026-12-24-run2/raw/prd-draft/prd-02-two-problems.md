## 1. Problem
[YOUR CALL: Which one problem does this PRD solve, and for whom?]
From your notes:
- Callers: "Callers get cut off when they pause to find an account number."
- Admins: "admins cannot tell which calls failed overnight."
- Constraint: "Engineering has time for one of these."

## 2. Evidence
- Caller cut-offs: the notes state "Callers get cut off when they pause to find an account number." Source: NOT STATED.
- Overnight failures: the notes state "admins cannot tell which calls failed overnight." Source: NOT STATED.

Gaps:
- How often each problem happens: MISSING.
- How many callers or admins are affected: MISSING.
- What each problem costs the user or the business: MISSING.
- How each problem was found (tickets, logs, interviews): MISSING.
- Why callers get cut off, such as a timeout setting: MISSING.
- How admins check for failed calls today: MISSING.
- Engineering effort for each option: MISSING.

## 3. Not doing
[YOUR CALL: What are we choosing not to do?]
From your notes: "Engineering has time for one of these." The notes do not say which one is ruled out.

## 4. The trade-off
- Side A: fix it so that "Callers" no longer "get cut off when they pause to find an account number."
- Side B: fix it so that "admins" can tell "which calls failed overnight."

[YOUR CALL: Which side of this trade-off do we take, and why?]
From your notes: "Engineering has time for one of these."

## 5. Success
[YOUR CALL: What result would prove this right, measured how, and by when?]
From your notes: Nothing in your input.

## 6. Requirements (draft)
Requirements 1 and 2 apply to Side A. Requirements 3 and 4 apply to Side B.

1. A caller who pauses to find an account number stays connected. (from "Callers get cut off when they pause to find an account number.") (depends on section 1)
2. After the pause, the caller can give the account number and continue the same call. (from "pause to find an account number") (depends on section 1)
3. An admin can see which calls failed overnight. (from "admins cannot tell which calls failed overnight.") (depends on section 1)
4. Each failed call is identified individually, so the admin can tell it apart from other calls. (from "which calls failed") (depends on section 1)

## 7. Risks and edge cases (suggested)
- Suggested: Waiting longer for all pauses could keep silent or abandoned calls open.
- Suggested: A caller may need more time than any fixed limit allows.
- Suggested: Background noise or talking to someone nearby during the pause could be read as the answer.
- Suggested: Failed may mean different things, such as a dropped call or a call that ended without solving the caller's need.
- Suggested: If the failure logging itself stops overnight, admins could wrongly think no calls failed.

## 8. Open questions
- Which of the two problems gets the engineering time?
- How long do callers pause when finding an account number?
- What counts as a failed call?
- What hours does overnight cover, and in which time zone?
- What happens to the problem that is not chosen?

## What I could not check
- Whether either problem happens as described, or how often.
- The cause of the cut-offs.
- Whether admins already have another way to find failed calls.
- Whether the two problems are linked, for example whether cut-off calls count as failed calls. The notes say "Separately", but give no detail.
- Engineering capacity and effort beyond "time for one of these."
- Who approves this PRD and when it is needed.