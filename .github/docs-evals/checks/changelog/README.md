# Changelog

| | |
| --- | --- |
| Tier | Deterministic. Flags only, never fails. |
| Status | Live |
| Job | `changelog` in `.github/workflows/docs-checks.yml` |
| Script | `scripts/flag_changes.py changelog` |

## What it checks

A pull request adds, changes, renames or removes a file under `changelog/`. The changelog is a historical record, so a person reviews each change to it. Vale still reports on changelog pages, but `apply_fixes.py` never edits them.

## Pass and fail

- Warning annotation on each changed changelog file.
- The job always passes. Flags go to the annotations and the job summary.

## Run it locally

```bash
python3 .github/docs-evals/scripts/flag_changes.py changelog --base origin/main
```
