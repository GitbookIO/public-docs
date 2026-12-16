#!/usr/bin/env python3
"""GitBook block checks: the block rules in block-rules.md that a script can decide.

Usage:
    python3 block_checks.py <file-or-folder>... [--base origin/main] [--json out.json]

What it does:
  1. Reads each Markdown file and skips fenced code blocks and inline code, so pages
     that document block syntax aren't checked against their own examples.
  2. Checks block structure: unknown tags, unclosed tags, children outside
     their parent, and required attributes. A broken block renders as raw text.
  3. Checks block shape: Markdown or another platform's syntax used
     where GitBook has a block.
     Files in a changelog folder are skipped: the changelog is a historical record
     and no checker suggests a change to it.
  4. With --base, keeps only findings on lines the branch added or changed. Run it
     from inside the repository.
  5. Prints a Markdown report. Exits 1 when a finding is "broken".

The block-choice rules need judgment and are checked by check.py.
Python 3.9+, standard library only. It never edits files.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

# Blocks with a closing tag.
PAIRED = {
    "hint", "tabs", "tab", "stepper", "step", "updates", "update", "columns", "column",
    "code", "content-ref", "prompt", "if", "openapi", "openapi-operation",
    "openapi-schemas", "swagger", "raw",
}
# Blocks whose closing tag is optional (it wraps a caption when present).
OPTIONAL_CLOSE = {"embed", "file"}
# Tags with no closing tag.
VOID = {"include", "else", "elif"}
KNOWN = PAIRED | OPTIONAL_CLOSE | VOID
PARENT = {"tab": "tabs", "step": "stepper", "update": "updates", "column": "columns"}
HINT_STYLES = {"info", "warning", "danger", "success"}
BUTTON_STYLES = {"primary", "secondary"}

TAG = re.compile(r"\{%-?\s*(end)?([@\w][\w@/.-]*)\s*(.*?)-?%\}")
ATTR = re.compile(r'([\w-]+)\s*=\s*"([^"]*)"')
FENCE = re.compile(r"^\s*(?:[-*+]\s+|\d+\.\s+|>\s*)*(`{3,}|~{3,})\s*([\w+-]*)")
INLINE_CODE = re.compile(r"`[^`\n]*`")

FOREIGN = [
    (re.compile(r"^>\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]", re.I), "a GitHub alert", "a hint block"),
    (re.compile(r"^:::\s*(note|tip|info|warning|danger|caution|important)\b", re.I), "an admonition (:::)", "a hint block"),
    (re.compile(r"^!!!\s+\w+"), "an admonition (!!!)", "a hint block"),
    (re.compile(r"<(Note|Warning|Tip|Info|Callout|Check)\b"), "a callout component", "a hint block"),
    (re.compile(r"<(Tabs|Tab|TabItem|CodeGroup)\b"), "a tabs component", "a tabs block"),
    (re.compile(r"<(Steps|Step)\b"), "a steps component", "a stepper block"),
    (re.compile(r"<(Accordion|AccordionGroup|Expandable)\b"), "an accordion component", "<details> with a <summary>"),
    (re.compile(r"<(CardGroup|Card)\b"), "a card component", 'a cards table (<table data-view="cards">)'),
]
BOLD_LABEL = re.compile(
    r"^(?:>\s*)?\*\*(Note|Warning|Tip|Important|Caution|Info|Heads up|Danger)(?::\*\*|\*\*:)", re.I
)
VIDEO_LINK = re.compile(
    r"^(?:<)?https?://(?:www\.)?(?:youtube\.com/watch|youtu\.be/|vimeo\.com/\d|loom\.com/share)\S*(?:>)?\s*$"
)
DIAGRAM_LINE = re.compile(r"[┌┐┘╔╗╝]|\+-{2,}\+|-{2,}>|={2,}>|<-{2,}")
ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

LEVEL_ORDER = {"broken": 0, "flagged": 1, "suggestion": 2}


def check_file(path):
    findings = []

    def add(line, rule, level, message):
        findings.append({"file": str(path), "line": line, "rule": rule, "level": level, "message": message})

    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    stack = []  # [name, line, child count, attrs]
    fence = None  # (marker char, length, language, start line)
    diagram_lines = 0
    cards_start = None
    cards_has_target = False

    def close_optional():
        while stack and stack[-1][0] in OPTIONAL_CLOSE:
            stack.pop()

    def inside(name):
        return any(entry[0] == name for entry in stack)

    for number, raw in enumerate(lines, 1):
        fenced = FENCE.match(raw)
        if fence:
            if fenced and fenced.group(1)[0] == fence[0] and len(fenced.group(1)) >= fence[1] and not fenced.group(2):
                if fence[2] in ("", "text", "txt", "plaintext") and diagram_lines >= 2:
                    add(fence[3], "Blocks.TextDiagram", "suggestion",
                        "This code block looks like a diagram drawn in text. A `mermaid` code block renders as a diagram.")
                fence = None
            elif DIAGRAM_LINE.search(raw):
                diagram_lines += 1
            continue
        if fenced:
            fence = (fenced.group(1)[0], len(fenced.group(1)), fenced.group(2).lower(), number)
            diagram_lines = 0
            continue

        line = INLINE_CODE.sub(lambda m: " " * len(m.group()), raw)
        stripped = line.strip()

        for tag in TAG.finditer(line):
            closing, name, rest = bool(tag.group(1)), tag.group(2), tag.group(3)
            if name.startswith("@"):
                continue  # integration blocks define their own tags
            attrs = dict(ATTR.findall(rest))
            if name not in KNOWN:
                add(number, "Blocks.UnknownTag", "broken", f"`{{% {'end' if closing else ''}{name} %}}` isn't a GitBook block tag.")
                continue
            if closing:
                if name in OPTIONAL_CLOSE:
                    if stack and stack[-1][0] == name:
                        stack.pop()
                    else:
                        add(number, "Blocks.UnclosedTag", "broken", f"`{{% end{name} %}}` has no opening `{{% {name} %}}`.")
                    continue
                close_optional()
                if stack and stack[-1][0] == name:
                    _, opened, children, _ = stack.pop()
                    if name == "columns" and children > 2:
                        add(opened, "Blocks.ColumnCount", "flagged", f"This columns block has {children} columns. Use two.")
                    if name == "tabs" and children == 1:
                        add(opened, "Blocks.SingleTabOrStep", "suggestion", "This tabs block has one tab. Remove the tabs or add the alternative.")
                    if name == "stepper" and children == 1:
                        add(opened, "Blocks.SingleTabOrStep", "suggestion", "This stepper has one step. Use plain text.")
                elif inside(name):
                    while stack[-1][0] != name:
                        unclosed, opened, _, _ = stack.pop()
                        add(opened, "Blocks.UnclosedTag", "broken", f"`{{% {unclosed} %}}` is never closed.")
                    stack.pop()
                else:
                    add(number, "Blocks.UnclosedTag", "broken", f"`{{% end{name} %}}` has no opening `{{% {name} %}}`.")
                continue

            close_optional()
            if name in PARENT:
                parents = [entry for entry in stack if entry[0] != "if"]
                if not parents or parents[-1][0] != PARENT[name]:
                    add(number, "Blocks.TagParent", "broken",
                        f"`{{% {name} %}}` must sit directly inside `{{% {PARENT[name]} %}}`.")
                else:
                    parents[-1][2] += 1
            if name == "hint":
                style = attrs.get("style")
                if style is None:
                    add(number, "Blocks.HintStyle", "flagged", "This hint has no style. Set `style` to info, warning, danger, or success.")
                elif style not in HINT_STYLES:
                    add(number, "Blocks.HintStyle", "broken", f'`style="{style}"` isn\'t a hint style. Use info, warning, danger, or success.')
            if name == "tab" and not attrs.get("title", "").strip():
                add(number, "Blocks.TabTitle", "flagged", "This tab has no title.")
            if name == "update":
                date = attrs.get("date")
                if not date or not ISO_DATE.match(date):
                    add(number, "Blocks.UpdateDate", "broken", "An update needs a `date` written as YYYY-MM-DD.")
            if name == "include":
                target = re.search(r'"([^"]+)"', rest)
                if target and target.group(1).endswith(".md") and "..." not in target.group(1).replace("../", ""):
                    if not (path.parent / target.group(1)).exists():
                        add(number, "Blocks.IncludedFile", "broken", f"The included file `{target.group(1)}` doesn't exist.")
            if name not in VOID:
                stack.append([name, number, 0, attrs])

        if "<details" in line:
            following = " ".join(lines[number - 1 : number + 3])
            if "<summary" not in following:
                add(number, "Blocks.DetailsSummary", "broken", "This `<details>` block has no `<summary>`, so it has no title to click.")
        for style in re.findall(r'class="button\s*([\w-]*)"', line):
            if style not in BUTTON_STYLES:
                add(number, "Blocks.ButtonStyle", "flagged", f'`class="button {style}"` isn\'t a button style. Use primary or secondary.')
        if '<table data-view="cards"' in line:
            cards_start, cards_has_target = number, False
        if cards_start and "data-card-target" in line:
            cards_has_target = True
        if cards_start and "</table>" in line:
            if not cards_has_target:
                add(cards_start, "Blocks.CardsTarget", "suggestion",
                    "These cards have no link target. Add a hidden `data-card-target` column so each card is clickable.")
            cards_start = None

        for pattern, what, block in FOREIGN:
            if pattern.search(stripped):
                add(number, "Blocks.ForeignSyntax", "flagged", f"This is {what} from another docs platform. In GitBook, use {block}.")
                break
        if BOLD_LABEL.match(stripped) and not inside("hint"):
            add(number, "Blocks.BoldLabel", "flagged", "A bold label is standing in for a callout. Use a hint block, or plain text.")
        if VIDEO_LINK.match(stripped):
            add(number, "Blocks.BareVideoLink", "suggestion", "A video link on its own line. An embed block shows the player.")

    for name, opened, _, _ in stack:
        if name not in OPTIONAL_CLOSE:
            add(opened, "Blocks.UnclosedTag", "broken", f"`{{% {name} %}}` is never closed.")
    return findings


def changed_lines(base):
    """Return {path: set(line numbers)} for lines the branch added or changed."""
    diff = subprocess.run(
        ["git", "diff", "--unified=0", f"{base}...HEAD", "--", "*.md"], capture_output=True, text=True
    )
    if diff.returncode != 0:
        sys.exit(f"git diff failed: {diff.stderr.strip()}")
    root = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
    changed, current = {}, None
    for line in diff.stdout.splitlines():
        if line.startswith("+++ "):
            current = str(Path(root) / line[6:]) if line.startswith("+++ b/") else None
        elif line.startswith("@@") and current:
            hunk = re.search(r"\+(\d+)(?:,(\d+))?", line)
            start, count = int(hunk.group(1)), int(hunk.group(2) or 1)
            changed.setdefault(current, set()).update(range(start, start + count))
    return changed


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    base = args[args.index("--base") + 1] if "--base" in args else None
    out = args[args.index("--json") + 1] if "--json" in args else None
    skip = {base, out, "--base", "--json"}
    paths = [Path(a) for a in args if a not in skip]

    changed = changed_lines(base) if base else None
    files = []
    for path in paths:
        files += sorted(path.rglob("*.md")) if path.is_dir() else [path]
    if changed is not None and not paths:
        files = [Path(p) for p in changed if Path(p).exists()]

    files = [p for p in files if "changelog" not in p.resolve().parts]
    findings = []
    for path in files:
        for finding in check_file(path):
            if changed is None or finding["line"] in changed.get(str(path.resolve()), ()):
                findings.append(finding)
    findings.sort(key=lambda f: (LEVEL_ORDER[f["level"]], f["file"], f["line"]))

    counts = {level: sum(f["level"] == level for f in findings) for level in LEVEL_ORDER}
    print(f"## Block checks: {'FAIL' if counts['broken'] else 'PASS'}\n")
    print(f"**Checked:** {len(files)} Markdown files. {counts['broken']} broken, "
          f"{counts['flagged']} flagged, {counts['suggestion']} suggestions.\n")
    if findings:
        print("| Result | File | Line | Rule | What to change |\n| --- | --- | --- | --- | --- |")
        for f in findings:
            message = f["message"].replace("|", "\\|")
            print(f"| {f['level'].capitalize()} | `{f['file']}` | {f['line']} | {f['rule']} | {message} |")
    if out:
        Path(out).write_text(json.dumps({"counts": counts, "findings": findings}, indent=2) + "\n")
    sys.exit(1 if counts["broken"] else 0)


if __name__ == "__main__":
    main()

