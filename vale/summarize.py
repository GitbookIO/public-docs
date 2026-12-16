#!/usr/bin/env python3
"""Summarize Vale JSON output as GitHub-flavored Markdown.

Usage:
  python3 vale/summarize.py alerts.json                 Print the summary (annotations go to stderr).
  python3 vale/summarize.py alerts.json --count-errors  Print the number of error-level alerts.
"""
import json
import sys
from collections import Counter

LEVELS = ("error", "warning", "suggestion")
MAX_ROWS = {"error": 200, "warning": 200, "suggestion": 100}
MAX_ANNOTATIONS = 50


def load(path):
    with open(path, encoding="utf-8") as handle:
        text = handle.read().strip()
    return json.loads(text) if text else {}


def flatten(data):
    rows = []
    for path, alerts in data.items():
        for alert in alerts:
            rows.append(
                {
                    "file": path,
                    "line": alert.get("Line", 0),
                    "col": (alert.get("Span") or [0])[0],
                    "level": alert.get("Severity", "suggestion"),
                    "check": alert.get("Check", ""),
                    "message": alert.get("Message", ""),
                }
            )
    rows.sort(key=lambda r: (r["file"], r["line"], r["col"]))
    return rows


def cell(text):
    return text.replace("|", "\\|").replace("\n", " ")


def table(rows, limit):
    out = ["| File | Line | Rule | Message |", "| --- | --- | --- | --- |"]
    for row in rows[:limit]:
        out.append(
            "| `%s` | %s | %s | %s |"
            % (row["file"], row["line"], row["check"], cell(row["message"]))
        )
    if len(rows) > limit:
        out.append("| | | | %d more not shown. Run Vale locally to see all of them. |" % (len(rows) - limit))
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    rows = flatten(load(args[0]))
    counts = Counter(r["level"] for r in rows)
    if "--count-errors" in sys.argv:
        print(counts["error"])
        return

    files = {r["file"] for r in rows}
    lines = ["## GitBook docs review", "", "Vale results for the changed pages, using the GitBook rules and the Google package.", ""]
    lines.append(
        "%d error(s), %d warning(s) and %d suggestion(s) in %d page(s) with alerts."
        % (counts["error"], counts["warning"], counts["suggestion"], len(files))
    )
    lines += ["", "Errors fail the check. Warnings and suggestions are for information.", ""]
    lines += ["| Level | Count |", "| --- | --- |"]
    for level in LEVELS:
        lines.append("| %s | %d |" % (level, counts[level]))

    for level in ("error", "warning"):
        subset = [r for r in rows if r["level"] == level]
        if subset:
            lines += ["", "### %ss" % level.capitalize(), ""] + table(subset, MAX_ROWS[level])
    subset = [r for r in rows if r["level"] == "suggestion"]
    if subset:
        lines += ["", "<details><summary>Suggestions (%d)</summary>" % len(subset), ""]
        lines += table(subset, MAX_ROWS["suggestion"]) + ["", "</details>"]
    print("\n".join(lines))

    for level in ("error", "warning"):
        for row in [r for r in rows if r["level"] == level][:MAX_ANNOTATIONS]:
            message = row["message"].replace("%", "%25").replace("\r", "").replace("\n", " ")
            print(
                "::%s file=%s,line=%s,title=Vale %s::%s"
                % (level, row["file"], row["line"], row["check"], message),
                file=sys.stderr,
            )


if __name__ == "__main__":
    main()
