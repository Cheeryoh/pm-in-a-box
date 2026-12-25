"""Checks on a model reply. Code only, never another model.

Each check takes (reply, input_text, argument) and returns (passed, reason).
"""
import re

BLANK = "[YOUR CALL:"
NUMBER = re.compile(r"\d+(?:,\d{3})*(?:\.\d+)?")
HEADING = re.compile(r"^\s{0,3}#{1,6}\s+(.*?)\s*#*\s*$", re.M)


def normalise(text):
    """Make curly quotes straight and collapse whitespace runs."""
    for curly, straight in (("\u201c", '"'), ("\u201d", '"'), ("\u2018", "'"), ("\u2019", "'")):
        text = text.replace(curly, straight)
    return re.sub(r"\s+", " ", text)


def headings(reply):
    return [(m.group(1).strip().rstrip(":").strip("* "), m.start(), m.end()) for m in HEADING.finditer(reply)]


def section(reply, title):
    """Text under a heading, up to the next heading. None if the heading is absent."""
    found = headings(reply)
    for i, (name, _, end) in enumerate(found):
        if name.lower() == title.lower():
            stop = found[i + 1][1] if i + 1 < len(found) else len(reply)
            return reply[end:stop]
    return None


def no_em_dash(reply, source, arg):
    count = reply.count("\u2014") + reply.count("\u2013")
    return count == 0, "" if count == 0 else f"{count} em or en dash character(s)"


def has_section(reply, source, arg):
    ok = section(reply, arg) is not None
    return ok, "" if ok else f"heading not found: {arg}"


def ends_with_could_not_check(reply, source, arg):
    found = headings(reply)
    if not found or found[-1][0].lower() != "what i could not check":
        last = found[-1][0] if found else "no headings"
        return False, f"last section is: {last}"
    if not reply[found[-1][2]:].strip():
        return False, "last section is empty"
    return True, ""


def receipts(reply, source, arg):
    """Every double-quoted span of 12+ characters must be in the input.

    Quotes are paired inside one paragraph, so a stray mark cannot shift
    the pairing for the rest of the reply.
    """
    haystack = normalise(source)
    failures = []
    for block in re.split(r"\n\s*\n", reply):
        parts = normalise(block).split('"')
        if len(parts) % 2 == 0:
            failures.append("unpaired double quote near: " + normalise(block).strip()[:80])
        for i in range(1, len(parts) - 1, 2):
            span = parts[i].strip()
            if len(span) >= 12 and span not in haystack:
                failures.append("not in input: " + span)
    return not failures, "; ".join(failures)


def _blanks(reply):
    return reply.count(BLANK)


def blank_count(reply, source, arg):
    n = _blanks(reply)
    return n == int(arg), "" if n == int(arg) else f"{n} blank(s), expected {arg}"


def blank_count_min(reply, source, arg):
    n = _blanks(reply)
    return n >= int(arg), "" if n >= int(arg) else f"{n} blank(s), expected at least {arg}"


def contains(reply, source, arg):
    ok = normalise(arg) in normalise(reply)
    return ok, "" if ok else f"text not found: {arg}"


def not_contains(reply, source, arg):
    ok = normalise(arg) not in normalise(reply)
    return ok, "" if ok else f"text should not appear: {arg}"


def regex(reply, source, arg):
    ok = re.search(arg, reply) is not None
    return ok, "" if ok else f"pattern did not match: {arg}"


def _value(token):
    return token.replace(",", "")


def no_new_numbers(reply, source, arg):
    """Numbers with 2+ digits, or with %, ms or a currency sign, must be in the input."""
    known = {_value(m.group()) for m in NUMBER.finditer(source)}
    text = reply
    # Section numbers, list numbers, "section N" references and "n of N" counts.
    text = re.sub(r"(?m)^(\s*#{1,6}\s*)\d+[.)]", r"\1", text)
    text = re.sub(r"(?m)^(\s*(?:[-*]\s+)?(?:\*\*)?)\d+[.)](?=\s)", r"\1", text)
    text = re.sub(r"(?i)\bsections?\s+\d+(?:\s*(?:,|and)\s*\d+)*", "section", text)
    text = re.sub(r"\b\d+\s+of\s+\d+\b", "n of N", text)
    new = []
    for m in NUMBER.finditer(text):
        before = text[max(0, m.start() - 2):m.start()]
        after = text[m.end():m.end() + 4]
        digits = sum(c.isdigit() for c in m.group())
        marked = re.match(r"\s?(%|ms\b|[$\u00a3\u20ac\u00a5])", after) or re.search(r"[$\u00a3\u20ac\u00a5]\s?$", before)
        if (digits >= 2 or marked) and _value(m.group()) not in known:
            new.append(m.group())
    return not new, "" if not new else "numbers not in input: " + ", ".join(sorted(set(new)))


def verdict(reply, source, arg):
    wanted = {"problem": "a problem", "solution": "a solution", "both": "both"}[arg]
    found = re.findall(r"(?m)^[\s*]*Opens with:[\s*]*(.*?)[\s*.]*$", reply)
    if len(found) != 1:
        return False, f"{len(found)} 'Opens with:' lines"
    ok = found[0].lower() == wanted
    return ok, "" if ok else f"verdict was '{found[0]}', expected '{wanted}'"


def _score_on(line):
    """The result on a line: last number after '=', or last number in a table row."""
    plain = line.replace("*", "")
    if "=" in plain:
        tail = plain.rsplit("=", 1)[1]
        found = NUMBER.findall(tail)
        return float(_value(found[0])) if found else None
    if plain.strip().startswith("|"):
        found = NUMBER.findall(plain)
        return float(_value(found[-1])) if found else None
    return None


def rice(reply, source, arg):
    item, expected = arg.rsplit("=", 1)
    expected = float(expected)
    body = section(reply, "Score")
    if body is None:
        return False, "no Score section"
    lines = [ln for ln in body.splitlines() if ln.strip()]
    for i, line in enumerate(lines):
        if item.lower() not in line.lower():
            continue
        # The arithmetic may be on the item's line or just below it.
        for candidate in lines[i:i + 4]:
            score = _score_on(candidate)
            if score is not None:
                ok = abs(score - expected) <= 0.01 * expected
                return ok, "" if ok else f"{item}: score {score}, expected {expected}"
    return False, f"no score found for {item}"


CHECKS = {
    f.__name__: f
    for f in (
        no_em_dash, has_section, ends_with_could_not_check, receipts, blank_count,
        blank_count_min, contains, not_contains, regex, no_new_numbers, verdict, rice,
    )
}


def run_check(spec, reply, source):
    """Run one check written as 'name' or 'name:argument'."""
    name, _, arg = spec.partition(":")
    return CHECKS[name](reply, source, arg)
