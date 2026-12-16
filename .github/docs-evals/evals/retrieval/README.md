# Retrieval

| | |
| --- | --- |
| Tier | Graded against approved cases. Mostly deterministic, no judge needed for the score. |
| Status | Planned. Nothing runs yet. |
| Future job id | `retrieval` |

## What it measures

Searching the docs through the GitBook docs MCP server surfaces the right page and section for a question.

## Cases

Approved cases in `cases/`. Each case's `expected_sources` is the label.

## Inputs

- The search results the MCP server returns for each case's question.
- The case's `expected_sources`.

## Scoring

- Hit rate: the share of cases where an expected page appears in the top 5 results.
- Section hits are counted separately when the case names a section.

## Pass and fail

- Report only for now. Could gate later, since the score doesn't depend on a judge.
