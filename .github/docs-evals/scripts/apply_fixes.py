#!/usr/bin/env python3
"""Apply the confident Vale fixes to the files a pull request changed.

Usage:
    vale --config vale/.vale.ini --output=JSON <files> > alerts.json
    python3 apply_fixes.py alerts.json [--base origin/main] [--dry-run]

What it does:
  1. Reads Vale's JSON alerts.
  2. Keeps alerts at level "error". In this configuration an error is a rule with
     one correct fix; warnings and suggestions are left for a person.
  3. With --base, keeps only alerts on lines the branch added or changed.
  4. Applies each fix only if the text at the reported position is exactly what
     Vale matched. Anything else is skipped and reported, never guessed.
  5. Never edits the changelog or the policies, and never renames a UI label:
     a bold label, link text, or a heading is left for a person.
  6. Writes fixes.md (a summary for the pull request comment) and fixes.json.

Python 3.9+, standard library only. It edits files in place and never commits.
"""
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

# Rules whose replacement comes from the rule's own swap table.
REPLACE = {"WordList", "ClickOn", "Inclusive", "PlainWords", "Terms", "American", "TimeAnchored"}
# Case-sensitive rules: use the replacement exactly as written.
EXACT_CASE = {"WordList", "Terms"}
# Rules whose fix is to delete the matched word.
REMOVE = {"Filler", "Please", "TimeAnchoredWords"}
SHORTCUTS = {"⌘": "Cmd", "⌥": "Option", "⇧": "Shift", "⌃": "Ctrl", "⏎": "Enter"}
# Folders no fix touches. The changelog is a historical record, and policies are legal text.
SKIP_FOLDERS = {"changelog", "policies"}
# Rules that could rename a UI label or a page title. Inside a label they are left for a person.
LABEL_RULES = {"Ampersand", "Terms", "WordList"}


def in_label(line, start, end):
    """True when line[start:end] sits in bold text, link text, a heading, quotes, or a name."""
    if line.lstrip().startswith("#"):
        return True
    before = line[:start]
    if before.count("**") % 2 == 1:
        return True
    if before.rfind("[") > before.rfind("]") and "](" in line[end:]:
        return True
    # Quoted text names something exactly: ‘Domains & Routes’, “Gitbook”.
    if before.count("“") > before.count("”") or before.count("‘") > before.count("’"):
        return True
    # Part of a capitalized name: "Math & TeX", "Microsoft Writing Style Guide".
    matched = line[start:end]
    prev_cap = re.search(r"\b[A-Z]\w*\s+$", before) is not None
    next_cap = re.match(r"\s+[A-Z]", line[end:]) is not None
    if "&" in matched:
        i = line.index("&", start)
        return re.search(r"\b[A-Z]\w*\s*$", line[:i]) is not None and re.match(r"\s*[A-Z]", line[i + 1:]) is not None
    return matched[:1].isupper() and prev_cap and not re.search(r"[.!?:]\s+[A-Z]\w*\s+$", before) \
        and len(before.split()) > 1


def added_lines(base):
    """Map file -> set of line numbers the branch added or changed since base."""
    out = subprocess.run(
        ["git", "diff", "-U0", f"{base}...HEAD", "--", "*.md"],
        capture_output=True, text=True, check=True,
    ).stdout
    lines, current = defaultdict(set), None
    for row in out.splitlines():
        if row.startswith("+++ "):
            current = row[6:] if row.startswith("+++ b/") else None
        elif row.startswith("@@") and current:
            m = re.search(r"\+(\d+)(?:,(\d+))?", row)
            start, count = int(m.group(1)), int(m.group(2) or 1)
            lines[current].update(range(start, start + count))
    return lines


def replacement_for(alert):
    """The single replacement Vale suggests, from the action or the message."""
    params = (alert.get("Action") or {}).get("Params") or []
    if len(params) == 1:
        return params[0]
    m = re.search(r"Use '([^']+)', not '", alert.get("Message", ""))
    return m.group(1) if m else None


def match_case(replacement, matched):
    if matched[:1].isupper() and replacement[:1].islower():
        return replacement[:1].upper() + replacement[1:]
    return replacement


def remove_word(line, start, end):
    """Delete line[start:end] and tidy the space and capital it leaves behind."""
    before, after = line[:start], line[end:]
    # "more easily", "as simply as": deleting the word would break the phrase.
    if re.search(r"\b(?:more|most|as|so|very|quite|too|less|how)\s+$", before, re.I):
        return None
    if not after.strip() or after.lstrip()[:1] in ".!?:":
        if re.search(r"\b(?:and|or|to|the|a|an|of|is|are)\s*$", before, re.I):
            return None
    sentence_start = not before.strip() or re.search(r"(?:[.!?:]\s+|^[\s>*\-\d.]+|<(?:p|li|td|th|figcaption|h\d)>)$", before)
    if after.startswith(", ") and sentence_start:
        after = after[2:]  # "Of course, it works" -> "It works"
    elif after.startswith(","):
        before = before.rstrip(" ")  # "versions easily, finding" -> "versions, finding"
        if before.endswith(","):
            after = after[1:]  # "But, of course, that" -> "But, that"
    elif after.startswith(" "):
        after = after[1:]
    elif before.endswith(" "):
        before = before[:-1]
    if sentence_start:
        # Capitalize the first letter, past any opening markup such as "[" or "**".
        m = re.match(r"[\[*_(]*", after)
        i = m.end()
        if after[i:i + 1].islower():
            after = after[:i] + after[i].upper() + after[i + 1:]
    return before + after


def fix_line(rule, line, start, end, alert):
    """Return the fixed line, or None when this alert has no confident fix."""
    matched = line[start:end]
    if rule in LABEL_RULES and in_label(line, start, end):
        return None
    if rule in REPLACE:
        new = replacement_for(alert)
        if not new:
            return None
        # "documentation sites" -> "docs sites", not "docs site".
        if matched.endswith("s") and not matched.endswith("ss") and not new.endswith("s") \
                and matched[:-1].lower() != new.lower() and rule == "Terms":
            new += "s"
        # "Internet Protocol": a lowercased word inside a capitalized name is left alone.
        if new[:1].islower() and matched[:1].isupper() and re.match(r"[ -][A-Z]", line[end:end + 2]) \
                and rule in EXACT_CASE:
            return None
        if rule not in EXACT_CASE:
            new = match_case(new, matched)
        return line[:start] + new + line[end:]
    if rule in REMOVE:
        return remove_word(line, start, end)
    if rule == "EmDash":
        i = matched.index("—") + start
        # isspace also covers the non-breaking space, which Vale reads as a letter.
        left = "" if line[i - 1:i].isspace() else " "
        right = "" if line[i + 1:i + 2].isspace() else " "
        return line[:i] + left + "—" + right + line[i + 1:]
    if rule == "Ampersand":
        i = matched.index("&") + start
        return line[:i] + "and" + line[i + 1:]
    if rule == "Quotes":
        if "'" in matched:
            i = matched.index("'") + start
            return line[:i] + "’" + line[i + 1:]
        i = matched.index('"') + start
        opening = i == 0 or line[i - 1] in " \t([{—–-"
        return line[:i] + ("“" if opening else "”") + line[i + 1:]
    if rule == "Shortcuts":
        # "Shift ⇧" and "⌘ (Command)" already name the key; swapping the symbol doubles it.
        around = (line[max(0, start - 12):start] + line[end:end + 12]).lower()
        names = [SHORTCUTS[ch].lower() for ch in matched if ch in SHORTCUTS] + ["command", "control"]
        if any(re.search(rf"\b{n}\b", around) for n in names):
            return None
        return line[:start] + "".join(SHORTCUTS.get(ch, ch) for ch in matched) + line[end:]
    if rule == "BoldCode":
        return line[:start] + matched.replace("**", "") + line[end:]
    return None


def locate(line, alert):
    """Find the matched text on the line. Vale spans are 1-based and inclusive."""
    matched = alert.get("Match", "")
    span = alert.get("Span") or [0, 0]
    start, end = span[0] - 1, span[1]
    if matched and line[start:end] == matched:
        return start, end
    if matched and line.count(matched) == 1:
        start = line.index(matched)
        return start, start + len(matched)
    return None


def main(argv):
    if not argv or argv[0].startswith("-"):
        sys.exit(__doc__)
    alerts_by_file = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    dry_run = "--dry-run" in argv
    only = added_lines(argv[argv.index("--base") + 1]) if "--base" in argv else None

    fixed, skipped, untouched = [], [], 0
    for path, alerts in sorted(alerts_by_file.items()):
        file = Path(path)
        if SKIP_FOLDERS & set(file.parts):
            untouched += sum(a.get("Severity") == "error" for a in alerts)
            continue
        lines = file.read_text(encoding="utf-8").split("\n")
        todo = [a for a in alerts if a.get("Severity") == "error"]
        if only is not None:
            todo = [a for a in todo if a["Line"] in only.get(path, ())]
        # Right to left, bottom to top, so earlier positions stay valid.
        todo.sort(key=lambda a: (a["Line"], (a.get("Span") or [0])[0]), reverse=True)
        for alert in todo:
            rule = alert["Check"].split(".")[-1]
            row = alert["Line"] - 1
            entry = {"file": path, "line": alert["Line"], "rule": rule, "match": alert.get("Match", "")}
            pos = locate(lines[row], alert) if 0 <= row < len(lines) else None
            new = fix_line(rule, lines[row], pos[0], pos[1], alert) if pos else None
            if new is not None and new == lines[row]:
                continue  # an overlapping alert already fixed this
            if new is None:
                skipped.append({**entry, "message": alert.get("Message", "")})
                continue
            fixed.append({**entry, "before": lines[row].strip(), "after": new.strip()})
            lines[row] = new
        if not dry_run and any(f["file"] == path for f in fixed):
            file.write_text("\n".join(lines), encoding="utf-8")

    fixed.reverse()
    skipped.reverse()
    Path("fixes.json").write_text(json.dumps({"fixed": fixed, "skipped": skipped}, indent=2, ensure_ascii=False))
    out = [f"## Style fixes {'that would be' if dry_run else ''} applied: {len(fixed)}".replace("  ", " "), ""]
    for f in fixed:
        out.append(f"- `{f['file']}` line {f['line']} ({f['rule']}): “{f['match']}”")
    if skipped:
        out += ["", f"## Left for a person: {len(skipped)}", ""]
        for s in skipped:
            out.append(f"- `{s['file']}` line {s['line']} ({s['rule']}): {s['message']}")
    Path("fixes.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"fixed {len(fixed)}, left for a person {len(skipped)}, "
          f"not touched in {' and '.join(sorted(SKIP_FOLDERS))}: {untouched}")


if __name__ == "__main__":
    main(sys.argv[1:])

