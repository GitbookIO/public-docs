# Case format

A case is one question with what a good answer must and must not contain. All judge-graded evals share the same cases. Each eval picks the cases it needs, for example retrieval uses `expected_sources` and must-not-say uses `must_not_say`.

Cases are YAML files, one case per file. `schema.json` in this folder is the machine-readable version of this page.

## Folders

- `examples/`: format examples only. They have `example: true` and are never run.
- Real cases go in a folder per docs area, such as `cases/developers/` or `cases/documentation/`, once the first ones are written.

## Fields

| Field | Required | Description |
| --- | --- | --- |
| `id` | yes | Unique, lowercase, words separated by hyphens. Matches the file name. |
| `example` | no | `true` for format examples. Example cases are never run. |
| `status` | yes | `proposed` or `approved`. Only approved cases run. A person approves each case. |
| `severity` | yes | `high`, `medium` or `low`. How much a wrong answer hurts a reader. |
| `question` | yes | The question as a reader or agent would ask it. |
| `expected_sources` | yes | Pages that should answer the question. Each entry has a `page` path from the repository root and an optional `section` heading. |
| `facts` | yes | Statements a correct answer must contain. Each has a `text` and an optional `source` page. |
| `must_not_say` | no | Claims a correct answer must not make. Each has a `text` and a `match` of `exact` (text match) or `claim` (judge decides). |
| `expected_behavior` | no | `answer` (default), `clarify` or `not_covered`. Used by the ambiguity eval. |
| `task` | no | For task-success: `goal` and `success_check`. |
| `evals` | yes | Which evals use this case, such as `[regressions, retrieval, must-not-say]`. |
| `origin` | yes | Where the case came from. `type` is `fix`, `assistant-feedback`, `coverage-gap` or `manual`. `ref` is a link or id. |
| `notes` | no | Anything a reviewer should know. |

## Writing a good case

- Write facts that a judge can check, such as a method name, a setting or a limit. Avoid facts like "explains it clearly".
- Add a `must_not_say` entry when the docs used to say something wrong. That's the regression you want to catch again.
- Keep the question in the reader's words, not the page title.
