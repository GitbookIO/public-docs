# Task success

| | |
| --- | --- |
| Tier | Graded by running the task. Uses a judge only where the result can't be checked by code. |
| Status | Planned. Nothing runs yet. |
| Future job id | `task-success` |

## What it measures

An agent can follow a guide from start to end and get a working result, such as a successful API call.

## Cases

Approved cases with a `task` block that says what to build and how to check the result.

## Inputs

- An agent with the docs MCP server and a sandbox to run commands in.
- Test credentials for any API the task calls, stored as repository secrets, never in case files.
- The case's `task.success_check`.

## Scoring

- Pass or fail per run, from `task.success_check`.
- Score: runs passed out of 3. The report also lists the step where failed runs stopped.

## Pass and fail

- Report only for now. Needs a sandbox and test accounts before it can run in CI.

## Open questions

- Which sandbox to run in, and which test organization and site to use.
