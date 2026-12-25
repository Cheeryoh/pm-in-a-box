"""Run the tool test sets against a pinned model. Standard library only.

  python evals/run.py                      run every case, then report
  python evals/run.py --tool NAME          run one tool's cases, then report
  python evals/run.py --case NAME ID       run one case, then report
  python evals/run.py --recheck            re-run checks on saved replies, no model calls
  python evals/run.py --one NAME FILE      run one input and print the reply
  python evals/run.py --record NAME        record the tool's example run

Add --date NAME to choose the results folder under evals/results.
A first input line reading SYNTHETIC TEACHING INPUT is a label for people.
It is removed before the model sees the input, and checks use the sent text.
Exit code is 0 when cases fail. Failures are data.
"""
import argparse
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from checks import run_check

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ["problem-check", "prioritization-brief", "prd-draft", "synthesis", "pre-read-writer"]
GENERIC = ["no_em_dash", "receipts", "ends_with_could_not_check", "no_new_numbers"]
LABEL = "SYNTHETIC TEACHING INPUT"
CONFIG = json.loads((ROOT / "evals" / "config.json").read_text(encoding="utf-8"))


def read(path):
    return Path(path).read_text(encoding="utf-8")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def sha(data):
    if isinstance(data, str):
        data = data.encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def system_prompt(tool):
    return read(ROOT / "tools" / "_shared" / "RULES.md") + "\n\n" + read(ROOT / "tools" / tool / "PROMPT.md")


def sent_text(text):
    """The input as the model receives it: without the label line."""
    first, _, rest = text.partition("\n")
    return rest.lstrip("\n") if first.strip() == LABEL else text


def executable(name):
    """Find the program. On Windows, skip the .cmd shim: it breaks long arguments."""
    found = shutil.which(name)
    if not found:
        raise SystemExit(f"program not found: {name}")
    path = Path(found)
    if path.suffix.lower() in (".cmd", ".bat"):
        direct = path.parent / "node_modules" / "@anthropic-ai" / "claude-code" / "bin" / "claude.exe"
        if direct.exists():
            return str(direct)
    return found


def command_line(tool_label):
    """The command as recorded, with the system prompt shown as a label."""
    values = {"{model}": CONFIG["model"], "{effort}": CONFIG["effort"], "{system_prompt}": tool_label}
    parts = [values.get(p, p) for p in CONFIG["command"]]
    return " ".join(f'"{p}"' if (not p or " " in p) else p for p in parts) + " < input"


def call_model(tool, text):
    """One call. No retries. Returns (reply, meta)."""
    values = {"{model}": CONFIG["model"], "{effort}": CONFIG["effort"], "{system_prompt}": system_prompt(tool)}
    args = [values.get(p, p) for p in CONFIG["command"]]
    args[0] = executable(args[0])
    # Do not pass a parent session's settings into the run.
    env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE") or k == "CLAUDE_CONFIG_DIR"}
    meta = {"ok": False, "models": [], "error": ""}
    with tempfile.TemporaryDirectory() as empty:
        try:
            done = subprocess.run(args, input=text.encode("utf-8"), capture_output=True, cwd=empty,
                                  env=env, timeout=CONFIG["timeout_seconds"])
        except subprocess.TimeoutExpired:
            meta["error"] = "timeout"
            return "", meta
    out = done.stdout.decode("utf-8", "replace")
    err = done.stderr.decode("utf-8", "replace")
    try:
        data = json.loads(out)
    except ValueError:
        meta["error"] = f"exit {done.returncode}: {err.strip() or out.strip()}"[:2000]
        return "", meta
    meta["models"] = sorted(data.get("modelUsage", {}))
    meta["duration_ms"] = data.get("duration_ms")
    meta["num_turns"] = data.get("num_turns")
    meta["usage"] = {k: v for k, v in data.get("usage", {}).items() if k.endswith("_tokens")}
    if done.returncode != 0 or data.get("is_error"):
        meta["error"] = f"exit {done.returncode}: {data.get('result') or err}"[:2000]
        return "", meta
    meta["ok"] = True
    return data.get("result", ""), meta


def log_call(results, label, meta):
    results.mkdir(parents=True, exist_ok=True)
    stamp = datetime.datetime.now().isoformat(timespec="seconds")
    with open(results / "calls.log", "a", encoding="utf-8", newline="\n") as handle:
        handle.write(f"{stamp} {label} ok={meta['ok']} models={','.join(meta['models'])}\n")


def cases(tool):
    path = ROOT / "tools" / tool / "tests" / "cases.jsonl"
    if not path.exists():
        return []
    return [json.loads(line) for line in read(path).splitlines() if line.strip()]


def run_case(results, tool, case):
    text = sent_text(case["input"])
    reply, meta = call_model(tool, text)
    log_call(results, f"{tool}/{case['id']}", meta)
    write(results / "raw" / tool / f"{case['id']}.md", reply)
    meta.update({"label_stripped": text != case["input"], "input_sha256": sha(text), "prompt_sha256": sha(system_prompt(tool))})
    write(results / "raw" / tool / f"{case['id']}.meta.json", json.dumps(meta, indent=2) + "\n")
    print(f"ran {tool}/{case['id']} ok={meta['ok']} {meta['error']}", flush=True)


def evaluate(results, tool):
    rows = []
    for case in cases(tool):
        raw = results / "raw" / tool / f"{case['id']}.md"
        meta_path = raw.with_name(f"{case['id']}.meta.json")
        if not meta_path.exists():
            continue
        meta = json.loads(read(meta_path))
        reply = read(raw)
        source = sent_text(case["input"])
        checks = []
        if not meta["ok"]:
            checks.append({"check": "model_call", "passed": False, "reason": meta["error"]})
        elif meta.get("input_sha256") != sha(source):
            checks.append({"check": "stale_reply", "passed": False, "reason": "input changed after the run"})
        else:
            for spec in case["checks"]:
                passed, reason = run_check(spec, reply, source)
                checks.append({"check": spec, "passed": passed, "reason": reason})
        rows.append({
            "id": case["id"], "note": case.get("note", ""), "passed": all(c["passed"] for c in checks),
            "raw_reply": raw.relative_to(ROOT).as_posix(), "models": meta["models"], "checks": checks,
        })
    return rows


def clean(text):
    return text.replace("\u2014", "-").replace("\u2013", "-").replace("\n", " ").replace("|", "/")


def report(results):
    all_rows = {}
    for tool in TOOLS:
        rows = evaluate(results, tool)
        if rows:
            all_rows[tool] = rows
            write(results / f"{tool}.json", json.dumps({
                "tool": tool, "model": CONFIG["model"], "effort": CONFIG["effort"], "cases": rows,
            }, indent=2) + "\n")

    table = ["| Tool | Cases passed | Cases run |", "| --- | --- | --- |"]
    by_check, failures, models = {}, [], set()
    for tool, rows in all_rows.items():
        table.append(f"| {tool} | {sum(r['passed'] for r in rows)} | {len(rows)} |")
        for row in rows:
            models.update(row["models"])
            for c in row["checks"]:
                name = c["check"].partition(":")[0]
                counts = by_check.setdefault(name, [0, 0])
                counts[0] += c["passed"]
                counts[1] += 1
                if not c["passed"]:
                    failures.append((tool, row, c))
    total = [r for rows in all_rows.values() for r in rows]
    table.append(f"| Total | {sum(r['passed'] for r in total)} | {len(total)} |")

    lines = [f"# Test summary {results.name}", "",
             f"- Model: `{CONFIG['model']}`", f"- Effort: `{CONFIG['effort']}`",
             f"- Models the CLI reported: {', '.join(sorted(models)) or 'none'}",
             f"- Command: `{command_line('<RULES.md + PROMPT.md>')}`",
             "- One call per case. No retries.", "",
             "A passing test covers that case only.", "",
             "## Cases passed per tool", ""] + table
    lines += ["", "## Passes per check", "", "| Check | Passed | Run |", "| --- | --- | --- |"]
    lines += [f"| {n} | {p} | {t} |" for n, (p, t) in sorted(by_check.items())]
    lines += ["", "## Failures", ""]
    if not failures:
        lines.append("None.")
    else:
        lines += ["| Tool | Case | Check | Reason | Raw reply |", "| --- | --- | --- | --- | --- |"]
        for tool, row, c in failures:
            path = row["raw_reply"].split(f"{results.name}/", 1)[-1]
            lines.append(f"| {tool} | {row['id']} | `{clean(c['check'])}` | {clean(c['reason'])} | {path} |")
    lines += ["", "## Recorded examples", "",
              "Generic checks run on each recorded output: " + ", ".join(GENERIC) + ".",
              "no_new_numbers is skipped for prioritization-brief, which computes scores.", "",
              "| Tool | Generic checks failed | Input SHA-256 | Prompt SHA-256 | Output SHA-256 |",
              "| --- | --- | --- | --- | --- |"]
    for tool in TOOLS:
        path = ROOT / "tools" / tool / "examples" / "run.json"
        if path.exists():
            run = json.loads(read(path))
            source = sent_text(read(path.with_name("input.md")))
            reply = read(path.with_name("output.md"))
            bad = []
            for name in GENERIC:
                if name == "no_new_numbers" and tool == "prioritization-brief":
                    continue
                passed, reason = run_check(name, reply, source)
                if not passed:
                    bad.append(f"{name}: {clean(reason)}")
            lines.append(f"| {tool} | {'; '.join(bad) or 'none'} | `{run['input_sha256']}` "
                         f"| `{run['prompt_sha256']}` | `{run['output_sha256']}` |")
    if (results / "notes.md").exists():
        lines += ["", read(results / "notes.md").rstrip()]
    write(results / "SUMMARY.md", "\n".join(lines) + "\n")
    print("\n".join(table))
    for tool, row, c in failures:
        print(f"FAIL {tool}/{row['id']} {c['check']} :: {c['reason']}")


def record(results, tool):
    folder = ROOT / "tools" / tool / "examples"
    input_bytes = (folder / "input.md").read_bytes()
    text = sent_text(input_bytes.decode("utf-8"))
    reply, meta = call_model(tool, text)
    log_call(results, f"{tool}/example", meta)
    if not meta["ok"]:
        raise SystemExit(f"call failed: {meta['error']}")
    write(folder / "output.md", reply)
    write(folder / "run.json", json.dumps({
        "model": CONFIG["model"], "effort": CONFIG["effort"], "models_reported": meta["models"],
        "date": results.name[:10], "results_folder": results.name,
        "command": command_line(f"<tools/_shared/RULES.md + tools/{tool}/PROMPT.md>"),
        "input_sha256": sha(input_bytes), "sent_input_sha256": sha(text),
        "prompt_sha256": sha(system_prompt(tool)),
        "output_sha256": sha((folder / "output.md").read_bytes()),
    }, indent=2) + "\n")
    print(f"recorded {tool}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", default=datetime.date.today().isoformat())
    parser.add_argument("--tool", choices=TOOLS)
    parser.add_argument("--case", nargs=2, metavar=("TOOL", "ID"))
    parser.add_argument("--recheck", action="store_true")
    parser.add_argument("--one", nargs=2, metavar=("TOOL", "FILE"))
    parser.add_argument("--record", choices=TOOLS)
    args = parser.parse_args()
    results = ROOT / "evals" / "results" / args.date

    if args.one:
        reply, meta = call_model(args.one[0], sent_text(read(args.one[1])))
        if not meta["ok"]:
            raise SystemExit(f"call failed: {meta['error']}")
        print(reply)
        return
    # Run 1 sent the label line. Writing into it now would rewrite history.
    for path in results.glob("raw/*/*.meta.json"):
        if "label_stripped" not in json.loads(read(path)):
            raise SystemExit(f"{results.name} is an earlier run. Choose another --date.")
    if args.record:
        record(results, args.record)
        return
    if not args.recheck:
        if args.case:
            todo = [(args.case[0], c) for c in cases(args.case[0]) if c["id"] == args.case[1]]
        else:
            todo = [(t, c) for t in ([args.tool] if args.tool else TOOLS) for c in cases(t)]
        if not todo:
            raise SystemExit("no matching cases")
        with ThreadPoolExecutor(CONFIG["workers"]) as pool:
            list(pool.map(lambda pair: run_case(results, *pair), todo))
    report(results)


if __name__ == "__main__":
    main()
