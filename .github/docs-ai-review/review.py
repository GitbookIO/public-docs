#!/usr/bin/env python3
"""AI review of docs pull requests: duplicates across the site, block choice, and lean changes.

Usage:
    python3 review.py [--base HEAD^1] [--summary FILE] [--comment] [--out findings.json]

What it does:
  1. Lists the Markdown files the pull request changes in the five content folders.
  2. Sends the diff, the edited pages and an index of every page to a model, with
     two read-only tools: search the docs and read a page. The model returns its
     findings through a third tool with a fixed schema.
  3. Checks every finding: known rule, a changed file, a line the pull request
     added, and for duplicates a page that exists. Anything else is dropped.
  4. Writes notice annotations and a job summary, and with --comment keeps one
     pull request comment up to date.

It never fails the pull request: problems are reported as notices and it exits 0.
The rules live in rules.md and the instructions in prompt.md, next to this file.

Environment:
    DOCS_REVIEW_API_KEY   API key. Without it the review is skipped.
    DOCS_REVIEW_BASE_URL  OpenAI-compatible API. Default: https://openrouter.ai/api/v1
    DOCS_REVIEW_MODEL     Model id. Default: anthropic/claude-opus-5.5
    DOCS_REVIEW_MAX_TURNS Tool-use turns before the model must answer. Default: 12
    GITHUB_TOKEN, GITHUB_REPOSITORY, GITHUB_EVENT_PATH   Used by --comment.

Python 3.9+, standard library only.
"""
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
FOLDERS = ("documentation", "developers", "guides", "changelog", "policies")
RULES = ("duplicate", "block-choice", "lean", "faq", "doc-type")
MARKER = "<!-- docs-ai-review -->"
MAX_FINDINGS = 15
MAX_PAGE_CHARS = 40_000      # edited pages sent in full up to this size each
MAX_PROMPT_PAGES = 120_000   # and up to this size in total
DEFAULT_BASE_URL = "https://openrouter.ai/api/v1"
DEFAULT_MODEL = "anthropic/claude-opus-5.5"


def log(kind, message):
    """Print a GitHub workflow command such as ::notice:: or ::warning::."""
    print(f"::{kind}::{message}")


def git(*args):
    return subprocess.run(["git", "-c", "core.quotePath=false", *args],
                          capture_output=True, text=True, check=True).stdout


# ---------- What the pull request changes ----------

def changed_files(base):
    """Changed Markdown files in the content folders, without SUMMARY.md: {path: status}."""
    files = {}
    for row in git("diff", "--name-status", "--diff-filter=ACMRD", base, "HEAD").splitlines():
        parts = row.split("\t")
        path = parts[-1]
        if path.endswith(".md") and path.split("/")[0] in FOLDERS and not path.endswith("SUMMARY.md"):
            files[path] = parts[0][0]
    return files


def added_lines(base, paths):
    """{path: set of line numbers} added or changed in the new version of each file."""
    out, current, lines = git("diff", "-U0", base, "HEAD", "--", *paths), None, {}
    for row in out.splitlines():
        if row.startswith("+++ "):
            current = row[6:] if row.startswith("+++ b/") else None
        elif row.startswith("@@") and current:
            m = re.search(r"\+(\d+)(?:,(\d+))?", row)
            start, count = int(m.group(1)), int(m.group(2) or 1)
            lines.setdefault(current, set()).update(range(start, start + count))
    return lines


def numbered(text, added=None, start=1):
    """Prefix each line with its number, and mark added lines with '+'."""
    rows = []
    for i, line in enumerate(text.split("\n"), start):
        mark = "+" if added and i in added else " "
        rows.append(f"{i:>5}{mark} {line}")
    return "\n".join(rows)


def page_index():
    """One line per page: path, title and description, so the model sees the whole site."""
    rows = []
    for folder in FOLDERS:
        for path in sorted(Path(folder).rglob("*.md")):
            if path.name == "SUMMARY.md" or ".gitbook" in path.parts:
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            title = re.search(r"^#\s+(.+)$", text, re.M)
            desc = re.search(r"^description:\s*>?-?\s*(.*)$", text, re.M)
            line = f"{path} | {title.group(1).strip() if title else ''}"
            if desc and desc.group(1).strip():
                line += f" | {desc.group(1).strip()[:160]}"
            rows.append(line)
    return "\n".join(rows)


# ---------- Read-only tools for the model ----------

def safe_path(path):
    """Resolve a model-supplied path, allowing only Markdown in the content folders."""
    p = Path(str(path).lstrip("/"))
    if p.suffix != ".md" or ".." in p.parts or not p.parts or p.parts[0] not in FOLDERS:
        return None
    return p if p.is_file() else None


def tool_search(args):
    query = str(args.get("query", "")).strip()
    if not query:
        return "Give a query."
    folder = args.get("folder")
    paths = [folder] if folder in FOLDERS else list(FOLDERS)
    mode = "-E" if args.get("regex") else "-F"
    result = subprocess.run(["git", "grep", "-n", "-i", "-I", mode, "-e", query, "--", *[f"{p}/*.md" for p in paths]],
                            capture_output=True, text=True)
    hits = [line[:240] for line in result.stdout.splitlines()]
    if not hits:
        return "No matches."
    more = f"\n... {len(hits) - 40} more matches. Narrow the query." if len(hits) > 40 else ""
    return "\n".join(hits[:40]) + more


def tool_read(args):
    path = safe_path(args.get("path", ""))
    if not path:
        return "Not found. Paths look like documentation/folder/page.md."
    lines = path.read_text(encoding="utf-8", errors="replace").split("\n")
    try:
        start = max(1, int(args.get("start_line") or 1))
        end = min(len(lines), int(args.get("end_line") or start + 299), start + 399)
    except (TypeError, ValueError):
        start, end = 1, min(len(lines), 300)
    return f"{path} lines {start}-{end} of {len(lines)}\n" + numbered("\n".join(lines[start - 1:end]), start=start)


TOOLS = [
    {"type": "function", "function": {
        "name": "search_docs",
        "description": "Search all published docs pages for text. Case-insensitive. Returns path:line:text for up to 40 matches.",
        "parameters": {"type": "object", "properties": {
            "query": {"type": "string", "description": "Text to find, such as a key phrase or term from the added content."},
            "regex": {"type": "boolean", "description": "Treat the query as an extended regular expression."},
            "folder": {"type": "string", "enum": list(FOLDERS)}},
            "required": ["query"]}}},
    {"type": "function", "function": {
        "name": "read_page",
        "description": "Read a docs page with line numbers, up to 400 lines at a time.",
        "parameters": {"type": "object", "properties": {
            "path": {"type": "string"}, "start_line": {"type": "integer"}, "end_line": {"type": "integer"}},
            "required": ["path"]}}},
    {"type": "function", "function": {
        "name": "submit_review",
        "description": "Submit the final findings. Call once. An empty list is a good result when nothing needs to change.",
        "parameters": {"type": "object", "properties": {"findings": {"type": "array", "maxItems": MAX_FINDINGS, "items": {
            "type": "object", "properties": {
                "rule": {"type": "string", "enum": list(RULES)},
                "file": {"type": "string", "description": "Changed file the finding is about."},
                "line": {"type": "integer", "description": "An added line (marked +) in that file."},
                "message": {"type": "string", "description": "What to change and why, in one to three sentences."},
                "evidence": {"type": "string", "description": "For duplicate: the existing page path, and section if any. Otherwise a short quote."}},
            "required": ["rule", "file", "line", "message", "evidence"]}}},
            "required": ["findings"]}}},
]


# ---------- Model ----------

def chat(messages, tool_choice="auto"):
    base_url = (os.environ.get("DOCS_REVIEW_BASE_URL") or DEFAULT_BASE_URL).rstrip("/")
    body = {"model": os.environ.get("DOCS_REVIEW_MODEL") or DEFAULT_MODEL, "messages": messages,
            "tools": TOOLS, "tool_choice": tool_choice, "max_tokens": 6000}
    if "openrouter.ai" in base_url:
        body["usage"] = {"include": True}
    request = urllib.request.Request(f"{base_url}/chat/completions", data=json.dumps(body).encode(), headers={
        "Authorization": f"Bearer {os.environ['DOCS_REVIEW_API_KEY']}", "Content-Type": "application/json",
        "X-Title": "GitBook docs AI review"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=300) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            # 429 and OpenRouter's 402 for too many requests in flight are worth a retry.
            if (error.code < 500 and error.code not in (402, 429)) or attempt == 2:
                raise RuntimeError(f"API error {error.code}: {error.read()[:300].decode(errors='replace')}")
        except urllib.error.URLError as error:
            if attempt == 2:
                raise RuntimeError(f"API unreachable: {error.reason}")
        time.sleep(5 * (attempt + 1))


def run_agent(system, user, usage):
    content = user
    base_url = os.environ.get("DOCS_REVIEW_BASE_URL") or DEFAULT_BASE_URL
    if "openrouter.ai" in base_url and (os.environ.get("DOCS_REVIEW_MODEL") or DEFAULT_MODEL).startswith("anthropic/"):
        # Cache the large first message, so each tool-use turn doesn't pay for it again.
        content = [{"type": "text", "text": user, "cache_control": {"type": "ephemeral"}}]
    messages = [{"role": "system", "content": system}, {"role": "user", "content": content}]
    max_turns = int(os.environ.get("DOCS_REVIEW_MAX_TURNS") or 12)
    for turn in range(max_turns + 2):
        force = turn >= max_turns
        reply = chat(messages, {"type": "function", "function": {"name": "submit_review"}} if force else "auto")
        for key in ("prompt_tokens", "completion_tokens", "cost"):
            usage[key] = usage.get(key, 0) + ((reply.get("usage") or {}).get(key) or 0)
        message = reply["choices"][0]["message"]
        calls = message.get("tool_calls") or []
        messages.append({"role": "assistant", "content": message.get("content") or "", "tool_calls": calls} if calls
                        else {"role": "assistant", "content": message.get("content") or ""})
        if not calls:
            messages.append({"role": "user", "content": "Call submit_review with your findings, or an empty list."})
            continue
        for call in calls:
            name = call["function"]["name"]
            try:
                args = json.loads(call["function"].get("arguments") or "{}")
            except json.JSONDecodeError:
                args = {}
            if name == "submit_review":
                usage["turns"] = turn + 1
                return args.get("findings") or []
            usage["tool_calls"] = usage.get("tool_calls", 0) + 1
            result = tool_search(args) if name == "search_docs" else tool_read(args) if name == "read_page" else "Unknown tool."
            messages.append({"role": "tool", "tool_call_id": call["id"], "content": result})
    raise RuntimeError("The model did not submit a review.")


# ---------- Checking and reporting ----------

def validate(findings, files, added):
    kept, dropped = [], 0
    for f in findings if isinstance(findings, list) else []:
        try:
            rule, path, line = f["rule"], str(f["file"]).lstrip("/"), int(f["line"])
            message, evidence = str(f["message"]).strip()[:700], str(f.get("evidence", "")).strip()[:300]
        except (KeyError, TypeError, ValueError):
            dropped += 1
            continue
        ok = rule in RULES and path in files and line in added.get(path, ()) and message
        if ok and rule == "duplicate":
            ok = any(safe_path(p) for p in re.findall(r"[\w./-]+\.md", evidence))
        if not ok:
            dropped += 1
            continue
        kept.append({"rule": rule, "file": path, "line": line, "severity": "suggestion",
                     "message": message, "evidence": evidence})
    return kept[:MAX_FINDINGS], dropped


def changelog_findings(files, added):
    """The changelog is managed by the release notes process, so any change to it is flagged without the model."""
    found = []
    for path, status in files.items():
        if path.startswith("changelog/"):
            lines = sorted(added.get(path, ())) or [1]
            verb = "removed" if status == "D" else "added" if status == "A" else "changed"
            found.append({"rule": "changelog", "file": path, "line": lines[0], "severity": "suggestion",
                          "message": f"This changelog page was {verb}. The changelog is managed by the release notes process, so check with its owner first.",
                          "evidence": path})
    return found


def annotate(findings):
    for f in findings:
        text = f"{f['message']} Evidence: {f['evidence']}".replace("%", "%25").replace("\n", " ")
        print(f"::notice file={f['file']},line={f['line']},title=AI review ({f['rule']})::{text}")


def neutral(text):
    """Keep model text from pinging people or injecting HTML into the comment."""
    return text.replace("@", "@\u200b").replace("<", "&lt;").replace("|", "\\|").replace("\n", " ")


def report(findings, notes):
    out = [MARKER, "## AI docs review", ""]
    if findings:
        out += [f"{len(findings)} suggestion(s) on the lines this pull request adds. They never block the merge.", "",
                "| File | Rule | Suggestion | Evidence |", "| --- | --- | --- | --- |"]
        out += [f"| `{f['file']}`:{f['line']} | {f['rule']} | {neutral(f['message'])} | {neutral(f['evidence'])} |"
                for f in findings]
    else:
        out.append("No suggestions on the lines this pull request adds.")
    out += ["", f"<sub>{' · '.join(notes)}. Rules: `.github/docs-ai-review/rules.md`.</sub>"]
    return "\n".join(out) + "\n"


def upsert_comment(body):
    token, repo = os.environ.get("GITHUB_TOKEN"), os.environ.get("GITHUB_REPOSITORY")
    event_path = os.environ.get("GITHUB_EVENT_PATH")
    event = json.loads(Path(event_path).read_text()) if event_path else {}
    number = (event.get("pull_request") or {}).get("number")
    if not (token and repo and number):
        log("notice", "No pull request context, so no comment was posted.")
        return

    def api(method, url, data=None):
        request = urllib.request.Request(url, method=method, data=json.dumps(data).encode() if data else None, headers={
            "Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"})
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)

    base = f"https://api.github.com/repos/{repo}/issues"
    existing = [c for c in api("GET", f"{base}/{number}/comments?per_page=100") if MARKER in (c.get("body") or "")]
    if existing:
        api("PATCH", f"{base}/comments/{existing[0]['id']}", {"body": body})
    elif "No suggestions" not in body:
        api("POST", f"{base}/{number}/comments", {"body": body})


def main(argv):
    base = argv[argv.index("--base") + 1] if "--base" in argv else "HEAD^1"
    summary = argv[argv.index("--summary") + 1] if "--summary" in argv else None
    out_path = argv[argv.index("--out") + 1] if "--out" in argv else None

    files = changed_files(base)
    if not files:
        log("notice", "AI review: no Markdown changes in the content folders.")
        return
    live = [p for p, status in files.items() if status != "D"]
    added = added_lines(base, live) if live else {}
    flagged = changelog_findings(files, added)
    if not os.environ.get("DOCS_REVIEW_API_KEY"):
        log("notice", "AI review skipped: the DOCS_REVIEW_API_KEY secret isn't available (not added yet, or a pull request from a fork).")
        annotate(flagged)
        return
    diff = git("diff", "-U3", base, "HEAD", "--", *files)
    pages, budget = [], MAX_PROMPT_PAGES
    for path in live:
        text = Path(path).read_text(encoding="utf-8", errors="replace")
        if len(text) <= MAX_PAGE_CHARS and len(text) <= budget:
            budget -= len(text)
            pages.append(f'<page path="{path}">\n{numbered(text, added.get(path))}\n</page>')
        else:
            pages.append(f'<page path="{path}">Too long to include. Use read_page. Added lines: {sorted(added.get(path, []))[:200]}</page>')

    system = (HERE / "prompt.md").read_text(encoding="utf-8").replace("{rules}", (HERE / "rules.md").read_text(encoding="utf-8"))
    user = ("<site_index>\n" + page_index() + "\n</site_index>\n\n"
            "<pr_diff>\n" + diff[:150_000] + "\n</pr_diff>\n\n"
            "<edited_pages>\n" + "\n\n".join(pages) + "\n</edited_pages>\n\n"
            "Review the added lines (marked + in edited_pages) against the rules. Search the site before you "
            "report or rule out a duplicate. Then call submit_review.")

    started, usage = time.time(), {}
    try:
        raw = run_agent(system, user, usage)
    except (RuntimeError, KeyError, IndexError, ValueError) as error:
        log("warning", f"AI review did not complete: {error}")
        return
    findings, dropped = validate(raw, files, added)
    findings = flagged + findings

    cost = f"about ${usage['cost']:.2f}" if usage.get("cost") else "cost not reported"
    notes = [f"Model: {os.environ.get('DOCS_REVIEW_MODEL') or DEFAULT_MODEL}",
             f"{len(files)} file(s)", f"{usage.get('tool_calls', 0)} searches and reads",
             f"{int(time.time() - started)}s", cost]
    if dropped:
        notes.append(f"{dropped} finding(s) dropped by validation")
    body = report(findings, notes)

    annotate(findings)
    if summary:
        with open(summary, "a", encoding="utf-8") as fh:
            fh.write(body.replace(MARKER + "\n", ""))
    if out_path:
        Path(out_path).write_text(json.dumps({"findings": findings, "dropped": dropped, "usage": usage}, indent=2))
    print(body)
    if "--comment" in argv:
        try:
            upsert_comment(body)
        except urllib.error.URLError as error:
            log("warning", f"Could not post the review comment: {error}")


if __name__ == "__main__":
    main(sys.argv[1:])
