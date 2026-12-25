# PRD draft: Northwind Voice

## 1. Problem
[YOUR CALL: Which one problem does this PRD solve, and for whom?]

From your notes, there are two candidates:
- Callers: "Callers get cut off when they pause to find an account number."
- Admins: "admins cannot tell which calls failed overnight."

## 2. Evidence
The notes state two problems. They name no source for either.
- "Callers get cut off when they pause to find an account number." Source: NOT STATED.
- "admins cannot tell which calls failed overnight." Source: NOT STATED.

Gaps:
- How often each problem happens: MISSING.
- How many callers or admins are affected: MISSING.
- What harm each problem causes: MISSING.
- How each problem was found (reports, logs, research): MISSING.
- How long a pause leads to a cut-off: MISSING.
- What admins use today to find failed calls: MISSING.
- Engineering effort for each option: MISSING.

## 3. Not doing
[YOUR CALL: What are we choosing not to do?]

From your notes: "Engineering has time for one of these." The notes do not say which one is ruled out.

## 4. The trade-off
- Side A: Fix it so that "Callers get cut off when they pause to find an account number" is no longer true, and leave the admin problem.
- Side B: Fix it so that "admins cannot tell which calls failed overnight" is no longer true, and leave the caller problem.

[YOUR CALL: Which side of this trade-off do we take, and why?]

## 5. Success
[YOUR CALL: What result would prove this right, measured how, and by when?]

From your notes: Nothing in your input.

## 6. Requirements (draft)
Requirements 1 and 2 are alternatives. Keep the one that matches your choice.

1. A caller who pauses to find an account number is not cut off during that pause. ("Callers get cut off when they pause to find an account number.") (depends on section 1) (depends on section 3) (depends on section 4)
2. An admin can see which calls failed overnight. ("admins cannot tell which calls failed overnight.") (depends on section 1) (depends on section 3) (depends on section 4)

## 7. Risks and edge cases (suggested)
- Suggested: Waiting longer for all pauses could leave silent or abandoned calls open (caller option).
- Suggested: A caller may need more time than any set limit, so decide what happens then (caller option).
- Suggested: The meaning of a failed call may be unclear, such as whether a cut-off call counts (admin option).
- Suggested: The meaning of overnight may differ across time zones or business hours (admin option).
- Suggested: A list of failed calls could expose caller details to people who should not see them (admin option).

## 8. Open questions
- How long do callers pause when they look for an account number?
- What cuts the call off?
- What counts as a failed call?
- What hours does overnight cover?
- Which admins need this, and what do they do once they know a call failed?
- Are any of the cut-off calls among the overnight failures?
- How much time does engineering have?

## What I could not check
- Whether either problem happens as described, or how often.
- Whether the two problems share a cause.
- Whether engineering can deliver either option in the time available.
- Whether the product already has a setting or report that addresses either problem.
- The input is labelled "SYNTHETIC TEACHING INPUT", so it may not describe a real product or real users.