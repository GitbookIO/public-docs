# Regressions

| | |
| --- | --- |
| Tier | Judge-graded against approved cases. The only judge eval that may block a pull request later. |
| Status | Planned. Nothing runs yet. |
| Future job id | `regressions` |

## What it measures

A docs change doesn't break questions that the docs answered correctly before.

## Cases

All cases in `cases/` with `status: approved` whose `expected_sources` include a page the pull request changes. Cases that don't touch changed pages are skipped.

## Inputs

- An answer to each case's question from an agent that reads the docs only through the GitBook docs MCP server.
- Two versions of the docs: the base branch and the pull request.
- The case's `facts` and `must_not_say`, graded by the judge in `judges/`.

## Scoring

- Each case runs 3 times on the base and 3 times on the pull request.
- A case passes a run when the judge finds every fact and no `must_not_say` claim.
- A case passes a version when it passes at least 2 of its 3 runs.

## Pass and fail

- Flag: a case passes on the base and fails on the pull request. Only these new failures count.
- Ignore: cases that fail on both versions. Those belong in a report, not in this pull request.
- Starts as report only. Blocking needs stable results and a way for a reviewer to accept a failure with a reason.

## Open questions

- Whether the MCP server can read a change request or branch that isn't published yet. Comparing base and pull request depends on this.
- Cost and run time per pull request.
