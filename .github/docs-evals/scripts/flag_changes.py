#!/usr/bin/env python3
"""Flag pull request changes that need a person, without ever failing the check.

Usage:
    python3 flag_changes.py images    [--base HEAD^1] [--summary summary.md]
    python3 flag_changes.py changelog [--base HEAD^1] [--summary summary.md]

images     Flags each changed Markdown page that contains an image, because an
           image can need a human check (alt text, screenshots out of date).
           The check looks at the whole page, not only the changed lines.
changelog  Flags every changed file under changelog/, because the changelog is a
           historical record and a change to it needs a person.

Prints a ::warning workflow command per finding and appends a Markdown summary to
the file given with --summary. The exit code is always 0 unless git fails.
Python 3.9+, standard library only.
"""
import re
import subprocess
import sys
from pathlib import Path

CONTENT = ("documentation/", "developers/", "changelog/", "guides/", "policies/")
IMAGE = re.compile(
    r"!\[[^\]]*\]\(|<img\b|<picture\b|<figure\b|\]\([^)]*\.(?:png|jpe?g|gif|webp|svg|avif)(?:[?#][^)]*)?\)",
    re.I,
)
FENCE = re.compile(r"^\s*(?:[-*+>]\s+|\d+\.\s+)*(`{3,}|~{3,})")


def changed(base, filters=("ACMRD",)):
    out = subprocess.run(
        ["git", "-c", "core.quotePath=false", "diff", "--name-status", f"--diff-filter={filters[0]}", base, "HEAD"],
        capture_output=True, text=True, check=True,
    ).stdout
    rows = []
    for row in out.splitlines():
        parts = row.split("\t")
        rows.append((parts[0][0], parts[-1]))
    return rows


def images_in(path):
    """Return (count, first line number) of images outside code fences."""
    count, first, fence = 0, None, None
    for number, line in enumerate(Path(path).read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        m = FENCE.match(line)
        if m:
            fence = None if fence == m.group(1)[0] else (fence or m.group(1)[0])
            continue
        if fence:
            continue
        hits = len(IMAGE.findall(line))
        if hits:
            count += hits
            first = first or number
    return count, first


def main(argv):
    if not argv or argv[0] not in ("images", "changelog"):
        sys.exit(__doc__)
    mode = argv[0]
    base = argv[argv.index("--base") + 1] if "--base" in argv else "HEAD^1"
    summary = argv[argv.index("--summary") + 1] if "--summary" in argv else None

    findings = []
    if mode == "images":
        for status, path in changed(base, ("ACMR",)):
            if path.endswith(".md") and path.startswith(CONTENT) and not path.endswith("SUMMARY.md"):
                count, first = images_in(path)
                if count:
                    findings.append((path, first, f"This page has {count} image(s). Check the images and alt text before merging."))
        title = "Pages with images"
        empty = "No changed page contains an image."
    else:
        for status, path in changed(base):
            if path.startswith("changelog/"):
                verb = {"A": "added", "M": "changed", "D": "removed", "R": "renamed", "C": "copied"}.get(status, "changed")
                findings.append((path, None, f"This changelog file was {verb}. The changelog is a historical record, so a person reviews changes to it."))
        title = "Changelog changes"
        empty = "This pull request doesn't touch changelog/."

    for path, line, message in findings:
        where = f"file={path}" + (f",line={line}" if line else "")
        print(f"::warning {where},title={title}::{message}")

    out = [f"## {title}", ""]
    if findings:
        out += ["Flagged for a person. This never fails the check.", "", "| File | What to check |", "| --- | --- |"]
        out += [f"| `{p}`{f':{l}' if l else ''} | {m} |" for p, l, m in findings]
    else:
        out.append(empty)
    text = "\n".join(out) + "\n"
    if summary:
        with open(summary, "a", encoding="utf-8") as fh:
            fh.write(text + "\n")
    else:
        print(text, file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1:])
