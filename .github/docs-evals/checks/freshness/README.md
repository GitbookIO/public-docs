# Freshness

| | |
| --- | --- |
| Tier | Deterministic. Can gate a pull request. |
| Status | Planned. Nothing runs yet. |
| Future job id | `freshness` |

## What it checks

Pages don't mention things that have been renamed or removed. The first version works from a list of retired terms. A broader stale-content report can come later.

## Inputs

- A list of retired terms and their replacements, kept in this folder as `retired-terms.yaml` once the check exists.
- Names the pull request removes from the OpenAPI spec.
- Markdown files in the published content folders.

## Pass and fail

- Fail: a changed page uses a retired term.
- Warn: an unchanged page uses a retired term. This reports existing debt without blocking unrelated pull requests.
- Report only: pages not updated in a long time. Age alone doesn't mean a page is wrong, so this never fails.

## Open questions

- Who maintains the retired-terms list, and whether a product release should add to it.
