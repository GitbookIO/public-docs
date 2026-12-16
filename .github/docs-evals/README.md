# Docs checks

This folder holds the setup for automated checks on docs pull requests. Nothing here is published to the docs site. Git Sync only publishes the folders listed in `gitbook-docs.yaml` (`documentation`, `developers`, `changelog`, `guides` and `policies`), and these files sit outside them.

The long-term goal is to merge docs pull requests automatically once they pass a set of checks, whether a person or an agent opened them. This is the foundation: one check today, a structure for more, and no blocking yet.

## What runs

The workflow `.github/workflows/docs-checks.yml` runs on every pull request to `main`.

| Job | What it does |
| --- | --- |
| `Vale` | Checks style and spelling on the Markdown files the pull request changes. |
| `Docs checks passed` | Combines the results of the jobs above into one status. |

`Docs checks passed` is the status to require if these checks ever gate merging. It fails if any job it depends on failed or was cancelled.

### Warning mode

The checks report only. Vale findings show as warning annotations on the changed lines in the pull request's **Files changed** tab and in the workflow run. The Vale job passes whatever it finds, so `Docs checks passed` also passes. This lets the rules get tuned on real pull requests before anything can block a merge.

Vale reports only on lines the pull request adds or changes (`filter_mode: added`), so existing content does not produce findings. Pull requests from forks get the same annotations, because they are written to the run log and need no write access.

### Start blocking later

1. Give rules you trust the `error` level in their `.yml` file.
2. Set `fail_on_error: true` on the Vale step. The job then fails only on error-level findings.
3. Require `Docs checks passed` in the branch protection rules for `main`.

Warnings never fail the job, so a rule can stay at `warning` while it is being tuned.

## What Vale checks

Vale reads `.vale.ini` at the repository root. It lints Markdown in the five content folders and skips `SUMMARY.md`.

| Rule | Level | What it flags |
| --- | --- | --- |
| `GitBook.Simplicity` | warning | Words like "just", "simply" and "easily" that judge how easy a task is. |
| `GitBook.Hype` | warning | Promotional words like "seamless", "game-changing" and "cutting-edge". |
| `GitBook.Headings` | warning | Headings that are not in sentence case. |
| `Vale.Spelling` | warning | Misspelled words. Terms in the vocabulary pass. |
| `Vale.Terms` | warning | Vocabulary terms with the wrong capitalization, such as "Gitbook" or "git sync". |
| `Vale.Repetition` | warning | Repeated words, such as "the the". |

GitBook block syntax such as `{% hint %}` and heading anchors are ignored, and so are code blocks and inline code.

## Where things live

```
.vale.ini                                   Vale configuration, which folders and styles apply
.github/
  workflows/docs-checks.yml                 The workflow
  docs-evals/
    README.md                               This file
    styles/
      GitBook/                              Our rules, one .yml file per rule
      config/vocabularies/GitBook/
        accept.txt                          Product terms that are always spelled this way
```

## Run Vale locally

1. Install Vale. On macOS, run `brew install vale`. Other platforms are covered in the [Vale installation guide](https://vale.sh/docs/install).
2. From the repository root, lint one file or folder:

```bash
vale documentation/getting-started/quickstart.md
vale documentation/collaborate
```

3. To lint every Markdown file your branch changed:

```bash
vale $(git diff --name-only --diff-filter=ACMR origin/main...HEAD -- '*.md')
```

Locally, Vale reports on whole files. In the pull request it reports on changed lines only, so you can see more findings locally than in CI.

## Add a rule

1. Create a file in `.github/docs-evals/styles/GitBook/`, for example `Contractions.yml`. Every rule in this folder runs automatically because `.vale.ini` uses the `GitBook` style.
2. Copy the closest existing rule and adjust it. For a list of words to avoid, copy `Simplicity.yml`:

```yaml
extends: existence
message: "Avoid '%s'."
level: warning
ignorecase: true
tokens:
  - utilize
```

3. Run `vale` on a file that should trigger it and on one that should not.
4. Start the rule at `warning`. Move it to `error` once it has run on real pull requests without false positives.

Vale supports more rule types, such as `substitution`, `occurrence` and `conditional`. See the [Vale styles reference](https://vale.sh/docs/styles).

To change which folders or file types a rule applies to, edit the section headers in `.vale.ini`.

## Add a vocabulary term

Add the term on its own line in `.github/docs-evals/styles/config/vocabularies/GitBook/accept.txt`. Terms pass the spelling check, and `Vale.Terms` flags other capitalizations of them. If a product name keeps its capitals in headings, also add it to the `exceptions` list in `styles/GitBook/Headings.yml`.

## Add another check

1. Add a job to `.github/workflows/docs-checks.yml`, for example a link checker or a frontmatter check.
2. Add the job's id to `needs` in the `docs-checks-passed` job.

Don't add a `paths:` filter to the workflow trigger. A workflow that is skipped never reports a status, and a required status that never reports blocks the pull request. Filter inside each job instead.

## Known limitations

- The Vale job installs the latest Vale release. Pin `version` on the action if a Vale update changes results.
- `GitBook.Simplicity` matches "just" inside hyphenated words such as "just-in-time".
- The heading rule needs every proper noun in its `exceptions` list. Expect a few false positives on product names until the list is complete.
