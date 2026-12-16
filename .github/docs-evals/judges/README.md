# Judges

Status: Planned. Nothing runs yet.

A judge is a model prompt that grades an answer against a case. It runs separately from the agent that wrote the answer, and it only sees the case, the answer and the pages the agent retrieved.

## What goes here

- One prompt file per judge, such as `facts.md` (are the facts present, is a must-not-say claim made) or `tone.md` (does the answer match the style rubric).
- One rubric file per judge, in YAML, that the prompt refers to.

## Rubric format

Each rubric lists the criteria the judge scores and what each score means:

```yaml
# Format sketch, not a real rubric.
judge: facts
output: per-item       # per-item (one verdict per fact or claim) or scale
criteria:
  - id: fact-present
    question: Does the answer state this fact, in any wording?
    verdict: [yes, no]
  - id: claim-made
    question: Does the answer make this claim, even indirectly?
    verdict: [yes, no]
```

## Rules for judges

- The judge returns structured output, one verdict per fact or claim, with a short reason. No free-form scores.
- A judge never sees which version of the docs, base or pull request, produced the answer.
- Change a prompt or rubric in its own pull request, and rerun the cases on the base branch to get a new baseline.
