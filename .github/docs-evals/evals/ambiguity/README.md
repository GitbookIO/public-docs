# Ambiguity

| | |
| --- | --- |
| Tier | Report only. Never blocks a pull request. |
| Status | Planned. Nothing runs yet. |
| Future job id | `ambiguity` |

## What it measures

Answers behave sensibly when a question matches several docs or none: they ask a clarifying question, name the options, or say the docs don't cover it.

## Cases

Approved cases with `expected_behavior` set to `clarify` or `not_covered`.

## Inputs

- An answer to each case's question from an agent that reads the docs only through the GitBook docs MCP server.
- The case's `expected_behavior`.

## Scoring

- The judge labels each answer as answered, clarified or not covered, and compares that with `expected_behavior`.
- Score: matching runs out of 3, tracked as a trend over time.

## Pass and fail

- No pass or fail. Results go to the report.
