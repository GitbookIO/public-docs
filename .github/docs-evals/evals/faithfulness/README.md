# Faithfulness

| | |
| --- | --- |
| Tier | Judge-graded against approved cases. Reports a score. |
| Status | Planned. Nothing runs yet. |
| Future job id | `faithfulness` |

## What it measures

Answers stay grounded in the docs. Every claim in an answer can be traced to a page the agent read.

## Cases

Approved cases in `cases/` that list this eval in `evals`.

## Inputs

- An answer to each case's question from an agent that reads the docs only through the GitBook docs MCP server.
- The pages and sections the agent retrieved for that answer.

## Scoring

- The judge splits the answer into claims and marks each one as supported or unsupported by the retrieved pages.
- Score: supported claims divided by all claims, averaged over 3 runs.

## Pass and fail

- Report only for now. A threshold can be set once there's a baseline.
