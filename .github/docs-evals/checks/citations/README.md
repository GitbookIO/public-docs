# Citations

| | |
| --- | --- |
| Tier | Deterministic. Can gate a pull request. |
| Status | Planned. Nothing runs yet. |
| Future job id | `citations` |

## What it checks

Every link in a changed page resolves, and every internal link points to a page that exists in the pull request's version of the docs.

## Inputs

- Markdown files changed in the pull request, in the published content folders.
- The page list from each content folder's `SUMMARY.md`, to resolve relative links.
- External URLs, checked with a HEAD or GET request.

## Pass and fail

- Fail: an internal link points to a file or anchor that doesn't exist.
- Fail: a page the pull request renames or removes is still linked from another page, and no redirect covers it.
- Warn: an external link returns an error or redirects. External sites can be down, so these don't fail the check.

## Open questions

- Which link checker to use, and whether to cache external results between runs.
- How to read redirects so a covered rename doesn't fail.
