# Blocks

| | |
| --- | --- |
| Tier | Deterministic. Fails the check when a block is broken. |
| Status | Live. The first check that can block a merge. |
| Job | `blocks` in `.github/workflows/docs-checks.yml` |
| Script | `block_checks.py` in this folder, written by Sarah Dugan |

## What it checks

GitBook blocks such as hints, tabs and steppers are written as `{% tag %}` pairs in Markdown. A broken tag renders as raw text on the published page, so the check treats a broken block like a link that doesn't resolve.

The script skips fenced code blocks and inline code, so pages that document block syntax aren't checked against their own examples. It also skips `changelog/`.

| Result | What it means | Rules |
| --- | --- | --- |
| Broken | Fails the job. | Unknown tag, tag that is never closed or has no opening tag, `tab`, `step`, `update` or `column` outside its parent, invalid hint style, missing update date, included file that doesn't exist, `<details>` with no `<summary>`. |
| Flagged | Annotation, no failure. | Hint with no style, tab with no title, more than two columns, invalid button style, Markdown or another platform's syntax standing in for a block (GitHub alerts, `:::` admonitions, callout, tabs, steps, accordion and card components), a bold "Note:" label instead of a hint. |
| Suggestion | Job summary only. | Tabs or stepper with one item, cards with no link target, a text diagram, a bare video link. |

`<details>` with a `<summary>` is valid, and it's the syntax the published docs use for expandable content. `{% expandable %}` isn't in the list of known tags, so it's reported as an unknown tag. Which of the two is correct is still open. If the team picks `{% expandable %}`, add `expandable` to `PAIRED` in the script.

## Run it locally

From the repository root:

```bash
python3 .github/docs-evals/checks/blocks/block_checks.py documentation developers guides
python3 .github/docs-evals/checks/blocks/block_checks.py documentation/some-page.md --base origin/main
```

With `--base`, only findings on lines the branch added or changed are kept. The script prints a Markdown report and exits 1 when something is broken. It never edits files.

## Inputs

- The Markdown files the pull request changes in the published content folders.

## Pass and fail

- Fail: at least one broken finding on an added or changed line.
- Pass: everything else, including flagged findings and suggestions.

## Not covered

The block-choice rules that need judgment, such as whether a note should be a hint, are for the planned AI review.
