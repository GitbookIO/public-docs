# Tone

| | |
| --- | --- |
| Tier | Report only. Never blocks a pull request. |
| Status | Planned. Nothing runs yet. |
| Future job id | `tone` |

## What it measures

Answers built from the docs match the docs style. The style of the pages themselves is checked by Vale, not here.

## Cases

Any approved case. Tone is graded on answers already produced for other evals, so it needs no cases of its own.

## Inputs

- Answers produced for the other evals.
- The rubric in `judges/`, based on the same style rules Vale uses.

## Scoring

- The judge scores each answer from 1 to 5 against the rubric.
- Tracked as an average over time.

## Pass and fail

- No pass or fail. The answering model affects tone as much as the docs do, so this stays a report.
