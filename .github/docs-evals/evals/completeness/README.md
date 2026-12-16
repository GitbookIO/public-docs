# Completeness

| | |
| --- | --- |
| Tier | Judge-graded against approved cases. Reports a score. |
| Status | Planned. Nothing runs yet. |
| Future job id | `completeness` |

## What it measures

Answers cover everything the question needs, including information spread across several pages, not only the top match.

## Cases

Approved cases with two or more entries in `expected_sources`.

## Inputs

- An answer to each case's question from an agent that reads the docs only through the GitBook docs MCP server.
- The case's `facts`, each tagged with the page it comes from.

## Scoring

- The judge marks each fact as present or missing.
- Score: facts present divided by all facts, averaged over 3 runs. Also reported per source page, to show which pages get missed.

## Pass and fail

- Report only for now.
