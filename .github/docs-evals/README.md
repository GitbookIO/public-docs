# Docs checks and evals

This folder holds internal tooling that tests our own docs on every pull request. It's not part of the GitBook product, and nothing here is published to the docs site. Git Sync only publishes the folders listed in `gitbook-docs.yaml` (`documentation`, `developers`, `changelog`, `guides` and `policies`), and these files sit outside them.

The long-term goal is to merge docs pull requests automatically once they pass a set of checks, whether a person or an agent opened them. Today four checks run: Vale, blocks, images and changelog. The other folders are placeholders that describe what each planned check or eval will do.

The Vale rules, the fix script and the block checker come from Sarah Dugan's docs review rules.

## Tiers

Checks and evals are grouped by how they're graded, which decides whether they can block a merge.

| Tier | Graded by | Can block a pull request |
| --- | --- | --- |
| Deterministic | Code. The same input always gives the same result. | Yes. Today only broken GitBook blocks do. |
| Judge-graded | A model judge against approved cases, 3 runs each. | Only regressions, later. The rest report a score. |
| Report only | A model judge, tracked as a trend. | No. |

## Status

| Name | Tier | Folder | Status |
| --- | --- | --- | --- |
| Vale (style and spelling) | Deterministic | `styles/`, `../../.vale.ini` | Live, warning mode |
| Blocks (GitBook block syntax) | Deterministic | `checks/blocks/` | Live, fails on broken blocks |
| Images | Deterministic | `checks/images/` | Live, flags only |
| Changelog | Deterministic | `checks/changelog/` | Live, flags only |
| Citations | Deterministic | `checks/citations/` | Planned |
| Cross-surface | Deterministic | `checks/cross-surface/` | Planned |
| Freshness | Deterministic | `checks/freshness/` | Planned |
| Regressions | Judge-graded | `evals/regressions/` | Planned |
| Faithfulness | Judge-graded | `evals/faithfulness/` | Planned |
| Completeness | Judge-graded | `evals/completeness/` | Planned |
| Retrieval | Judge-graded | `evals/retrieval/` | Planned |
| Must not say | Judge-graded | `evals/must-not-say/` | Planned |
| Task success | Judge-graded | `evals/task-success/` | Planned |
| Ambiguity | Report only | `evals/ambiguity/` | Planned |
| Tone | Report only | `evals/tone/` | Planned |

Each folder's README covers what it checks, its inputs, how it scores and when it passes or fails.

## Folders

```
.vale.ini                         Vale configuration (repository root)
.github/
  workflows/docs-checks.yml       The workflow that runs on pull requests
  docs-evals/
    README.md                     This file
    styles/                       Vale rules, the Google package and the vocabulary (live)
    scripts/                      Scripts the workflow runs, also usable locally
      apply_fixes.py              Applies the fixes for error-level Vale rules (dry run in CI)
      changed_files.sh            Lists the Markdown files a pull request changes
      vale_report.py              Turns Vale output into annotations and a summary
      flag_changes.py             The images and changelog flags
    checks/                       Deterministic checks, one folder each
      blocks/                     Live. Includes block_checks.py
      images/  changelog/         Live, flags only
      citations/  cross-surface/  freshness/    Planned
    evals/                        Judge-graded and report-only evals, one folder each
    cases/                        Shared question set for the evals, with SCHEMA.md and schema.json
      examples/                   Format examples, never run
    judges/                       Judge prompts and rubrics
    reports/                      Run output, ignored by Git
```

## How the pieces fit

1. **Checks** read the repository: Markdown pages, `SUMMARY.md` files and the OpenAPI spec. They need no cases.
2. **Cases** are questions with expected sources, facts and claims to avoid. A person approves each case before it runs.
3. **Evals** send each case's question to an agent that reads the docs only through the GitBook docs MCP server, then grade the answer with a judge from `judges/`.
4. **Reports** collect results per run. The workflow will upload them as artifacts.

## What runs today

The workflow `.github/workflows/docs-checks.yml` runs on every pull request, to any branch, so stacked pull requests are checked too. Each job looks at the Markdown files the pull request changes in the five content folders.

| Job | What it does | Can fail |
| --- | --- | --- |
| `Vale` | Checks style and spelling on added and changed lines. Annotates fixes and flags, reports suggestions in the job summary, and shows the fixes `apply_fixes.py` would make. | No |
| `Blocks` | Checks GitBook block syntax. See [checks/blocks](checks/blocks/README.md). | Yes, on a broken block |
| `Images` | Flags changed pages that contain an image. | No |
| `Changelog` | Flags any change under `changelog/`. | No |
| `Docs checks passed` | Combines the results of the jobs above into one status. | Yes, if any job above failed |

`Docs checks passed` is the status to require if these checks gate merging. It fails if any job it depends on failed or was cancelled.

### Warning mode for style

Style findings never block. Vale findings show as warning annotations on the changed lines in the pull request's **Files changed** tab, and the full list is in the job summary of the workflow run. GitHub shows only the first 10 warning annotations per step, so use the summary when there are more.

Vale reports only on lines the pull request adds or changes, so existing content doesn't produce findings. Pull requests from forks get the same annotations, because they are written to the run log and need no write access.

The `Blocks` job is the exception. A broken block renders as raw text on the published page, so it fails the job the way a broken link would. On `main` when this was added, the block checker found no broken blocks in the content folders.

### Vale levels

Vale levels describe what a finding needs, not how serious it is:

- `error`: one correct fix exists. `apply_fixes.py` can make it.
- `warning`: flagged for the author, who rewrites the sentence or decides.
- `suggestion`: report only. Listed in the job summary, never annotated.

`styles/README.md` lists every rule with its level and style guide entry.

### Fixes

`scripts/apply_fixes.py` reads Vale's JSON output and applies the fixes for the `error`-level rules. In CI it runs with `--dry-run` and shows what it would change in the job summary. CI does not commit anything yet. It skips `changelog/` and `policies/`, and it never renames a UI label such as bold text, link text or a heading.

The next step is to apply the fixes for the author, either as GitHub suggested changes or as a commit. A commit needs `contents: write` on the job and can't be pushed to a pull request from a fork. Suggested changes work on forks. That decision is still open.

### Start blocking style rules later

1. Pick the rules that should block, if any. Writing rules aren't meant to block a merge, so this may stay empty.
2. Add a step to the Vale job that fails when those rules fire on added lines. `vale_report.py` is the place to add it, because it already filters alerts to added lines.
3. Require `Docs checks passed` in the branch protection rules for `main`.

## What Vale checks

Vale reads `.vale.ini` at the repository root. It lints Markdown in the five content folders and skips `SUMMARY.md`. It runs three styles:

- `Vale`: spelling and repeated words, with the `GitBook` vocabulary.
- `Google`: Vale's Google package, set to a level per rule in `.vale.ini`.
- `GitBook`: GitBook's own rules, listed in `styles/README.md`.

GitBook block syntax such as `{% hint %}` and heading anchors are ignored, and so are code blocks and inline code.

## Run the checks locally

1. Install Vale. On macOS, run `brew install vale`. Other platforms are covered in the [Vale installation guide](https://vale.sh/docs/install). The workflow uses the version in `VALE_VERSION`.
2. From the repository root, lint a file or folder:

```bash
vale documentation/getting-started/quickstart.md
vale documentation/collaborate
```

3. To lint every Markdown file your branch changed:

```bash
vale $(git diff --name-only --diff-filter=ACMR origin/main...HEAD -- '*.md')
```

4. To see the fixes the script would make, and the block check:

```bash
files=$(git diff --name-only --diff-filter=ACMR origin/main...HEAD -- '*.md')
vale --output=JSON $files > alerts.json
python3 .github/docs-evals/scripts/apply_fixes.py alerts.json --base origin/main --dry-run
python3 .github/docs-evals/checks/blocks/block_checks.py $files --base origin/main
```

`apply_fixes.py` edits files in place unless you pass `--dry-run`, so use the dry run first. It writes `fixes.md` and `fixes.json` in the current folder, and Git ignores those and `alerts.json`.

Locally, Vale reports on whole files unless you filter. In the pull request it reports on changed lines only, so you can see more findings locally than in CI.

## Add a rule

1. Create a file in `styles/GitBook/`, for example `Utilize.yml`. Every rule in this folder runs automatically because `.vale.ini` uses the `GitBook` style.
2. Copy the closest existing rule and adjust it. For a list of words to avoid, copy `Hype.yml`:

```yaml
extends: existence
message: "Avoid '%s'."
level: warning
ignorecase: true
tokens:
  - utilize
```

3. Run `vale` on a file that should trigger it and on one that should not.
4. Pick the level by what a finding needs: `suggestion` for report only, `warning` when the author decides, `error` only when there is one correct fix.
5. For an `error` rule, also teach `scripts/apply_fixes.py` the fix. Add the rule name to `REPLACE` (swap table in the rule), `REMOVE` (delete the matched word) or write a case in `fix_line`. Alerts it can't fix are listed as left for a person.

Vale supports more rule types, such as `substitution`, `occurrence` and `conditional`. See the [Vale styles reference](https://vale.sh/docs/styles).

To change which folders or file types a rule applies to, edit the section headers in `.vale.ini`.

## Add a vocabulary term

Add the term on its own line in `styles/config/vocabularies/GitBook/accept.txt`. Terms pass the spelling check. Capitalization of product names is checked by `GitBook.Terms`, so add a swap there too if a term has a wrong spelling to catch. If a product name keeps its capitals in headings, also add it to the `exceptions` list in `styles/GitBook/Headings.yml`.

## Add a check or eval

1. Build it in its folder under `checks/` or `evals/`, and update that folder's README and the status table above.
2. Add a job to `.github/workflows/docs-checks.yml`. The workflow has a commented list of the planned job ids.
3. Add the job's id to `needs` in the `docs-checks-passed` job only if it should count toward the aggregate status. Report-only evals stay out of `needs`.

Don't add a `paths:` filter to the workflow trigger. A workflow that is skipped never reports a status, and a required status that never reports blocks the pull request. Filter inside each job instead.

## Add a case

Follow `cases/SCHEMA.md`. Start with `status: proposed`, and set `approved` once a person has reviewed it. Use `cases/examples/` as a model, but don't add real cases there.

## Known limitations and open decisions

- The fix script has run locally against copies of real pull requests. It has not run in GitHub Actions on a pull request that changes docs pages. The dry-run step is the first run there.
- The workflow downloads Vale from GitHub on each run and checks its SHA-256 sum. The version is pinned in `VALE_VERSION`.
- Whether fixes are committed to the author's branch or offered as suggested changes.
- Whether curly quotes (`GitBook.Quotes`, G-32) get fixed. Nearly every page uses straight quotes today, so it stays a suggestion until the team decides.
- Which syntax is right for expandable blocks, `<details>` or `{% expandable %}`. The block checker accepts `<details>` only.
- The three style guide entries left out of `GitBook.Terms` (see `styles/README.md`) need correcting in the style guide first.
- `GitBook.Headings` needs every proper noun in its `exceptions` list. Expect false positives on product names until the list is complete.
- The judge-graded evals depend on reading unpublished docs, a branch or change request, through the docs MCP server. That isn't confirmed yet.
- Not built yet: the AI review of the diff, the router that picks a route per pull request, and checks for change requests, which have no GitHub trigger.
