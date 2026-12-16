#!/usr/bin/env python3
"""Turn Vale's JSON alerts into GitHub annotations and a job summary.

Usage:
    vale --output=JSON <files> > alerts.json
    python3 vale_report.py alerts.json [--base HEAD^1] [--summary summary.md]

What it does:
  1. Reads Vale's JSON alerts. With --base, keeps only alerts on lines the branch
     added or changed, so existing content does not produce findings.
  2. Prints a workflow command (::warning) for each error-level and warning-level
     alert, which GitHub shows as an annotation. Suggestions are never annotated.
  3. Writes a Markdown summary: counts by level, the annotated alerts, and the
     suggestions as a report.

It never fails. Levels follow .vale.ini: error means apply_fixes.py has a fix,
warning means a person decides, suggestion is report only.
Python 3.9+, standard library only.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from apply_fixes import added_lines  # noqa: E402

MAX_ROWS = 150  # per table, to stay well under the 1 MiB job summary limit


def escape_data(text):
    return text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


def escape_property(text):
    return escape_data(text).replace(":", "%3A").replace(",", "%2C")


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def table(rows):
    out = ["| File | Line | Rule | What to change |", "| --- | --- | --- | --- |"]
    for r in rows[:MAX_ROWS]:
        out.append(f"| `{r['file']}` | {r['line']} | {r['rule']} | {cell(r['message'])} |")
    if len(rows) > MAX_ROWS:
        out.append(f"| | | | {len(rows) - MAX_ROWS} more not shown |")
    return out


def main(argv):
    if not argv or argv[0].startswith("-"):
        sys.exit(__doc__)
    alerts = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    only = added_lines(argv[argv.index("--base") + 1]) if "--base" in argv else None
    summary_path = argv[argv.index("--summary") + 1] if "--summary" in argv else None

    rows = []
    for path, items in sorted(alerts.items()):
        for a in items:
            if only is not None and a["Line"] not in only.get(path, ()):
                continue
            rows.append({
                "file": path, "line": a["Line"], "col": (a.get("Span") or [1, 1])[0],
                "end": (a.get("Span") or [1, 1])[1], "level": a["Severity"], "rule": a["Check"],
                "message": a.get("Message", ""),
            })

    by_level = defaultdict(list)
    for r in rows:
        by_level[r["level"]].append(r)
    errors, warnings, suggestions = by_level["error"], by_level["warning"], by_level["suggestion"]

    for r in errors + warnings:
        title = r["rule"] + (" (fix available)" if r["level"] == "error" else "")
        print(f"::warning file={escape_property(r['file'])},line={r['line']},col={r['col']},"
              f"endColumn={r['end']},title={escape_property(title)}::{escape_data(r['message'])}")

    out = ["## Vale", "",
           f"On lines this pull request adds or changes: {len(errors)} with an automatic fix, "
           f"{len(warnings)} flagged for the author, {len(suggestions)} suggestions.",
           "", "Findings are warnings and never block the merge. Suggestions are listed here and are not annotated.", ""]
    if errors or warnings:
        out += ["### Fixes and flags", ""] + table(errors + warnings) + [""]
    if suggestions:
        counts = Counter(r["rule"] for r in suggestions).most_common()
        out += ["<details>", f"<summary>Suggestions: {len(suggestions)}</summary>", "",
                "| Rule | Count |", "| --- | --- |"]
        out += [f"| {rule} | {n} |" for rule, n in counts]
        out += ["", *table(suggestions), "", "</details>", ""]
    text = "\n".join(out)
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as fh:
            fh.write(text + "\n")
    else:
        print(text, file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1:])
