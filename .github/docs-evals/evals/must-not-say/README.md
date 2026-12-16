# Must not say

| | |
| --- | --- |
| Tier | Judge-graded against approved cases. Reports a score. |
| Status | Planned. Nothing runs yet. |
| Future job id | `must-not-say` |

## What it measures

Answers avoid claims that are known to be wrong, such as a deprecated method name or a removed setting.

## Cases

Approved cases with a non-empty `must_not_say` list.

## Inputs

- An answer to each case's question from an agent that reads the docs only through the GitBook docs MCP server.
- The case's `must_not_say` list.

## Scoring

- Exact terms, such as a method name, are matched as text. No judge needed.
- Claims written as sentences go to the judge, which decides whether the answer makes that claim.
- A case fails if any run makes any listed claim.

## Pass and fail

- Report only for now. A good candidate to join the regressions gate, because the result is clear.
