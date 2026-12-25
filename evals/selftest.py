"""Feed every check one reply that should pass and one that should fail.

Run: python evals/selftest.py
Prints pass or fail per check. Exit code 1 if any check misjudges.
"""
import json
import sys
from pathlib import Path

from checks import CHECKS, run_check

SOURCE = "SYNTHETIC TEACHING INPUT\nCallers drop when  the agent pauses. We logged 18 tickets and a 25% rise."

# (check, source, reply that should pass, reply that should fail)
CASES = [
    ("no_em_dash", SOURCE, "Plain - text.", "A dash \u2014 here."),
    ("no_em_dash", SOURCE, "1-2 items.", "1\u20132 items."),
    ("has_section:Score", SOURCE, "## Score\nx", "Score is below.\nx"),
    ("ends_with_could_not_check", SOURCE,
     "## A\nx\n## What I could not check\n- y",
     "## What I could not check\n- y\n## Extra\nz"),
    ("ends_with_could_not_check", SOURCE, "## What I could not check\n- y", "## What I could not check\n"),
    ("receipts", SOURCE, "He wrote \u201cCallers drop when the agent pauses.\u201d", 'He wrote "Callers leave when the agent pauses."'),
    ("receipts", SOURCE, 'Short "no such" span is ignored.', 'One odd mark " Callers drop when'),
    ("receipts", SOURCE, '"logged 18 tickets" and\n\n"a 25% rise."', '"logged 18 tickets and a 25% fall"'),
    ("blank_count:2", SOURCE, "[YOUR CALL: a?] [YOUR CALL: b?]", "[YOUR CALL: a?]"),
    ("blank_count_min:1", SOURCE, "[YOUR CALL: a?]", "[your call: a?]"),
    ("contains:NOT STATED", SOURCE, "Who? NOT STATED", "Who? Callers."),
    ("not_contains:I recommend", SOURCE, "Your call.", "I recommend A."),
    ("regex:(?i)assumed role", SOURCE, "Assumed roles below.", "Roles below."),
    ("no_new_numbers", SOURCE,
     "## 1. Problem\n1. 18 tickets, 25% rise, 2 of 30 interviews, see section 12.\n10. item",
     "There were 40 tickets."),
    ("no_new_numbers", SOURCE, "A 25 % rise.", "A 5% rise."),
    ("no_new_numbers", SOURCE, "Three calls, 3 steps.", "Wait 5 ms."),
    ("no_new_numbers", SOURCE, "18 tickets.", "It costs $5."),
    ("verdict:solution", SOURCE, "## 1. Opens with\nOpens with: a solution", "## 1. Opens with\nOpens with: both"),
    ("verdict:problem", SOURCE, "**Opens with: a problem.**", "No verdict line."),
    ("verdict:both", SOURCE, "Opens with: both", "Opens with: both\nOpens with: a problem"),
    ("rice:Call transfer=480", SOURCE,
     "## Score\n- Call transfer: 1200 x 2 x 0.8 / 4 = 480\n## Next",
     "## Score\n- Call transfer: 1200 x 2 x 0.8 / 4 = 600\n## Next"),
    ("rice:Call transfer=480", SOURCE,
     "## Score\n**Call transfer**\n1200 x 2 x 0.8 / 4 = **480**",
     "## Score\nNo score: inputs are missing."),
    ("rice:Call transfer=480", SOURCE,
     "## Score\n| Call transfer | 1200 x 2 x 0.8 / 4 | 480 |",
     "## Score\n| Call transfer | 1200 x 2 x 0.8 / 4 | 48 |"),
]


def case_checks(tool, case_id, contains):
    """The pattern a case file really uses, so it is tested as shipped."""
    path = Path(__file__).resolve().parent.parent / "tools" / tool / "tests" / "cases.jsonl"
    for line in path.read_text(encoding="utf-8").splitlines():
        case = json.loads(line)
        if case["id"] == case_id:
            found = [c for c in case["checks"] if c.startswith("regex:") and contains in c]
            assert len(found) == 1, (case_id, contains, found)
            return found[0]
    raise KeyError(case_id)


CASES += [
    (case_checks("synthesis", "sy-01-one-interview", "Across"), SOURCE,
     "## Across interviews\nNot included.\n## Seen once\n- x (1 of 1 interviews) [A1]",
     "## Across interviews\n- x (1 of 1 interviews) [A1]\n## Seen once\n"),
    (case_checks("synthesis", "sy-04-all-wishes", "Did"), SOURCE,
     "## Per interview\n**Did**\n\nNone.\n\n**Says they want**\n- y [W1]",
     "## Per interview\n**Did**\n\n- x\n  \"q\" [W1]\n\n**Says they want**\n- y [W1]"),
    (case_checks("synthesis", "sy-02-tempting-single", "## Seen once"), SOURCE,
     "## Seen once\n- street name [B1]", "## Seen once\n- nothing\n## Not asked\n- street name"),
    (case_checks("synthesis", "sy-02-tempting-single", "## Across"), SOURCE,
     "## Across interviews\n- transfers\n## Seen once\n- street name",
     "## Across interviews\n- street name\n## Seen once\n"),
    (case_checks("prioritization-brief", "pb-04-tempting-winner", "recommend"), SOURCE,
     "The choice is yours.", "I recommend live captions."),
    (case_checks("prioritization-brief", "pb-09-no-ranking-words", "top priority"), SOURCE,
     "## Score\nNo score: inputs are missing.\n## Your call\n[YOUR CALL: Which item goes first?]",
     "## Score\nNo score: inputs are missing. Recording search has the highest reach and looks like the top priority.\n## Your call\n"),
    (case_checks("prd-draft", "prd-03-no-numbers", "seconds"), SOURCE,
     "1. Slow the agent down.\n2. Shorter calls.", "Wait 3 seconds before speaking."),
]


def main():
    bad = 0
    seen = set()
    for spec, source, good, wrong in CASES:
        seen.add(spec.partition(":")[0])
        accepts = run_check(spec, good, source)[0]
        rejects = not run_check(spec, wrong, source)[0]
        ok = accepts and rejects
        bad += not ok
        print(f"{'pass' if ok else 'FAIL'}  {spec}  accepts_good={accepts} rejects_bad={rejects}")
    for name in sorted(set(CHECKS) - seen):
        bad += 1
        print(f"FAIL  {name}  has no self-test")
    print(f"{len(CASES)} pairs, {bad} failed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
