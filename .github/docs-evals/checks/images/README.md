# Images

| | |
| --- | --- |
| Tier | Deterministic. Flags only, never fails. |
| Status | Live |
| Job | `images` in `.github/workflows/docs-checks.yml` |
| Script | `scripts/flag_changes.py images` |

## What it checks

A pull request changes a Markdown page that contains an image. Images can need a person: the screenshot may no longer match the product, or the alt text may be missing. In Sarah's plan, a page with an image can't merge itself.

The check looks at the whole page, not only the changed lines. It finds Markdown images, `<img>`, `<picture>` and `<figure>` tags, and links to image files, and ignores fenced code blocks.

## Pass and fail

- Warning annotation on the first image of each changed page that has one.
- The job always passes. Flags go to the annotations and the job summary.

## Run it locally

```bash
python3 .github/docs-evals/scripts/flag_changes.py images --base origin/main
```
