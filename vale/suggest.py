#!/usr/bin/env python3
"""Post Vale's confident fixes as one-click GitHub suggestions on a pull request.

Usage:
    vale --config vale/.vale.ini --output=JSON <files> > alerts.json
    python3 vale/suggest.py alerts.json --base <BASE_SHA> --head <HEAD_SHA> [--dry-run | --post]
                            [--repo OWNER/REPO] [--pr NUMBER]

What it does:
  1. Reads Vale's JSON alerts and keeps alerts at level "error".
  2. Combines every fixable alert on a line into ONE replacement line, using the same
     line-fixing logic as apply_fixes.py (right to left, exact match at the span, no label
     renames, nothing in changelog/ or policies/).
  3. Keeps only lines that GitHub's pull request diff can show on the right side: the lines
     the pull request added or changed plus their 3 lines of context (git diff -U3).
     Errors elsewhere stay in the job summary only.
  4. With --post, skips suggestions that github-actions[bot] already posted on the same
     path and line with the same body, then submits the rest as a single review.
     Without --post (or with --dry-run), prints the review payload and posts nothing.

Never edits files, never commits. A GitHub API problem prints a warning and exits 0, so
it never hides Vale's own error report. Python 3.9+, standard library only.

The constants and line-fixing functions below are copied verbatim from apply_fixes.py.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

BOT_LOGIN = "github-actions[bot]"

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



def run_git(*args):
    return subprocess.run(["git", "-c", "core.quotepath=off", *args],
                          capture_output=True, text=True, check=True).stdout


def diff_lines(base, head):
    """Map file -> set of right-side line numbers GitHub's PR diff shows (-U3: added + context)."""
    out = run_git("diff", "--no-color", "--no-ext-diff", "-U3", f"{base}...{head}", "--", "*.md")
    visible, current = defaultdict(set), None
    new_line = old_left = new_left = 0
    for row in out.splitlines():
        if old_left > 0 or new_left > 0:
            # Inside a hunk, counts decide where it ends, so a "+++" text line is not a header.
            tag = row[:1]
            if tag == "\\":
                continue
            if tag == "-":
                old_left -= 1
            elif tag == "+":
                new_left -= 1
                if current:
                    visible[current].add(new_line)
                new_line += 1
            else:
                old_left -= 1
                new_left -= 1
                if current:
                    visible[current].add(new_line)
                new_line += 1
            continue
        if row.startswith("diff --git "):
            current = None
        elif row.startswith("+++ "):
            path = row[4:].split("\t")[0]
            current = path[2:] if path.startswith("b/") else None
        elif row.startswith("@@"):
            m = re.match(r"@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", row)
            if m:
                old_left = int(m.group(1) if m.group(1) is not None else 1)
                new_line = int(m.group(2))
                new_left = int(m.group(3) if m.group(3) is not None else 1)
    return visible


def read_lines(path, head):
    """Lines of the file at the pull request head, or None when it can't be read."""
    try:
        return run_git("show", f"{head}:{path}").split("\n")
    except subprocess.CalledProcessError:
        return None


def build_suggestions(alerts_by_file, visible, head):
    """Return a list of {path, line, side, body, fixed} and a count of alerts left out."""
    suggestions, left_out = [], 0
    for path, alerts in sorted(alerts_by_file.items()):
        file = Path(path)
        errors = [a for a in alerts if a.get("Severity") == "error"]
        if SKIP_FOLDERS & set(file.parts):
            left_out += len(errors)
            continue
        shown = visible.get(path, set())
        in_diff = [a for a in errors if a.get("Line") in shown]
        left_out += len(errors) - len(in_diff)
        errors = in_diff
        if not errors:
            continue
        try:
            work = file.read_text(encoding="utf-8").split("\n")
        except OSError:
            left_out += len(errors)
            continue
        # Vale linted the checked-out file. A pull request run checks out a merge commit, so
        # only suggest where that line is identical at the head GitHub shows the reviewer.
        head_lines = read_lines(path, head)
        by_line = defaultdict(list)
        for alert in errors:
            by_line[alert["Line"]].append(alert)
        for number, group in sorted(by_line.items()):
            row = number - 1
            if not 0 <= row < len(work) or head_lines is None or row >= len(head_lines) \
                    or work[row] != head_lines[row]:
                left_out += len(group)
                continue
            line, messages = work[row], []
            # Right to left, so earlier positions stay valid.
            for alert in sorted(group, key=lambda a: (a.get("Span") or [0])[0], reverse=True):
                rule = alert["Check"].split(".")[-1]
                pos = locate(line, alert)
                new = fix_line(rule, line, pos[0], pos[1], alert) if pos else None
                if new is None:
                    left_out += 1
                    continue
                if new == line:
                    continue  # an overlapping alert already fixed this
                line = new
                message = alert.get("Message", "").strip()
                if message and message not in messages:
                    messages.append(message)
            if line != work[row]:
                suggestions.append({
                    "path": path, "line": number, "side": "RIGHT",
                    "body": comment_body(list(reversed(messages)), line), "fixed": line,
                })
    return suggestions, left_out


def comment_body(messages, fixed_line):
    run = max((len(m) for m in re.findall(r"`+", fixed_line)), default=0)
    fence = "`" * max(3, run + 1)
    listing = "\n".join(f"- {m}" for m in messages)
    return f"Vale found:\n\n{listing}\n\n{fence}suggestion\n{fixed_line}\n{fence}"


def gh_json(args, payload=None):
    cmd = ["gh", "api", *args]
    if payload is not None:
        cmd += ["--input", "-"]
    done = subprocess.run(cmd, input=None if payload is None else json.dumps(payload),
                          capture_output=True, text=True)
    if done.returncode != 0:
        raise RuntimeError((done.stderr or done.stdout).strip() or f"gh exited {done.returncode}")
    return done.stdout


def existing_bot_comments(repo, pr):
    """(path, line, body) of every review comment github-actions[bot] already posted."""
    text = gh_json(["--paginate", f"repos/{repo}/pulls/{pr}/comments"])
    decoder, index, seen = json.JSONDecoder(), 0, set()
    while index < len(text):
        while index < len(text) and text[index].isspace():
            index += 1
        if index >= len(text):
            break
        page, index = decoder.raw_decode(text, index)  # --paginate prints one array per page
        for c in page:
            if (c.get("user") or {}).get("login") != BOT_LOGIN:
                continue
            for line in (c.get("line"), c.get("original_line")):
                if line is not None:
                    seen.add((c.get("path"), line, c.get("body")))
    return seen


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("alerts", help="Vale JSON output")
    parser.add_argument("--base", default=os.environ.get("BASE_SHA"), help="base commit of the pull request")
    parser.add_argument("--head", default=os.environ.get("HEAD_SHA"), help="head commit of the pull request")
    parser.add_argument("--repo", default=os.environ.get("REPO"), help="OWNER/REPO")
    parser.add_argument("--pr", default=os.environ.get("PR_NUMBER"), help="pull request number")
    parser.add_argument("--dry-run", action="store_true", help="print the review and post nothing")
    parser.add_argument("--post", action="store_true", help="post the review (needs GH_TOKEN)")
    args = parser.parse_args(argv)
    if not args.base or not args.head:
        parser.error("--base and --head are required (or set BASE_SHA and HEAD_SHA)")
    posting = args.post and not args.dry_run
    if posting and not (args.repo and args.pr):
        parser.error("--post needs --repo and --pr (or set REPO and PR_NUMBER)")

    try:
        text = Path(args.alerts).read_text(encoding="utf-8").strip()
        alerts_by_file = json.loads(text) if text else {}
        visible = diff_lines(args.base, args.head)
        suggestions, left_out = build_suggestions(alerts_by_file, visible, args.head)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"::warning::Could not build fix suggestions: {error}")
        return 0
    print(f"{len(suggestions)} suggestion(s) on lines in the pull request diff; "
          f"{left_out} error alert(s) left for the job summary.")

    if posting:
        try:
            seen = existing_bot_comments(args.repo, args.pr)
            suggestions = [s for s in suggestions if (s["path"], s["line"], s["body"]) not in seen]
        except RuntimeError as error:
            print(f"::warning::Could not read existing review comments, skipping suggestions: {error}")
            return 0
        print(f"{len(suggestions)} new suggestion(s) after skipping ones already posted.")

    if not suggestions:
        print("No new suggestions to post.")
        return 0
    comments = [{k: s[k] for k in ("path", "line", "side", "body")} for s in suggestions]
    count = len(comments)
    review = {
        "commit_id": args.head,
        "event": "COMMENT",
        "body": f"Vale found {count} style error{'s' if count != 1 else ''} with a fix. "
                f"Apply the suggestions below, or batch them from the Files changed tab.",
        "comments": comments,
    }
    if not posting:
        print(json.dumps(review, indent=2, ensure_ascii=False))
        return 0
    try:
        gh_json(["--method", "POST", f"repos/{args.repo}/pulls/{args.pr}/reviews"], review)
        print(f"Posted one review with {count} suggestion(s).")
    except RuntimeError as error:
        print(f"::warning::GitHub did not accept the suggestions: {error}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
