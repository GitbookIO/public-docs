# AI docs review

An AI reviewer for pull requests to this repository. It reads the Markdown a pull request changes and suggests changes on three things:

1. **Site-wide context.** Is the added content already covered on another page, in any of the five folders? Each fact has one home, so it suggests editing or linking to the existing page instead.
2. **Block choice.** Is the right GitBook block used, and is a block used where plain text would be better?
3. **Lean changes.** Does the change add only what the reader needs, with no recaps, restated intros, extra hints or long FAQ answers?

It also checks that content sits in the right folder for its type, and flags any change to `changelog/`.

This is internal tooling for our own docs, not a GitBook product feature. It doesn't use the style guide, and it doesn't comment on wording or spelling.

Version 1 only suggests. It never fails or blocks a pull request.

## Files

| File | What it does |
| --- | --- |
| `rules.md` | The rules, in plain Markdown. Edit this file to change what the reviewer looks for. |
| `prompt.md` | The instructions to the model. The rules are inserted where it says `{rules}`. |
| `review.py` | The script. Python standard library only. |
| `../workflows/docs-ai-review.yml` | Runs the script on pull requests. |

## How it works

1. The script lists the Markdown files the pull request changes in `documentation`, `developers`, `guides`, `changelog` and `policies`. `SUMMARY.md` is skipped. With no such files, it stops.
2. It sends the model:
   - an index of every page on the site: path, title and description
   - the diff
   - each edited page in full, with line numbers and the added lines marked
3. The model can call two read-only tools on the checked-out repository, for up to 12 turns:
   - `search_docs`: `git grep` across the five folders, case-insensitive, up to 40 matches
   - `read_page`: a page with line numbers, up to 400 lines at a time
4. The model returns findings through a third tool, `submit_review`, with a fixed schema: rule, file, line, message and evidence.
5. The script checks each finding and drops it unless the rule is known, the file is one the pull request changed, and the line is one it added. A duplicate must name an existing page.
6. Findings are written as notice annotations, to the job summary, and to one pull request comment that's updated on each run. When there's nothing to suggest, no new comment is posted.

The site index gives the model a map of the whole site. The search tool lets it check key phrases from the added text against every page before it reports a duplicate, or rules one out.

## Set it up

An admin of this repository adds the API key as a secret:

1. Go to **Settings → Secrets and variables → Actions**.
2. Add a repository secret named `DOCS_REVIEW_API_KEY` with an OpenRouter API key.

Until the secret exists, the job runs, skips the review with a notice, and passes. Pull requests from forks don't get repository secrets, so they're skipped the same way.

Optional repository variables, under the same settings page:

| Variable | Default | Use |
| --- | --- | --- |
| `DOCS_REVIEW_MODEL` | `anthropic/claude-opus-5.5` | Any model with tool calling. `anthropic/claude-sonnet-5.5` costs about half as much. |
| `DOCS_REVIEW_BASE_URL` | `https://openrouter.ai/api/v1` | Any OpenAI-compatible chat completions API. |

## Run it locally

From the repository root, on a branch with changes:

```bash
export DOCS_REVIEW_API_KEY=...   # your own key, never committed
python3 .github/docs-ai-review/review.py --base origin/main --out findings.json
```

The script prints the annotations and the comment it would post. It only posts a comment when you pass `--comment`, which the workflow does.

## Cost and run time

Tested with `anthropic/claude-opus-5.5` on copies of real pull requests:

- A change to one to four pages: 10 to 15 seconds, about $0.15 to $0.50.
- A 31-file change: about 15 seconds. About $0.05 with prompt caching, $1.30 without.

The script turns on prompt caching for Anthropic models on OpenRouter, so later turns don't pay for the first message again.

## Safety

The pull request content is written by its author, so the reviewer treats it as untrusted:

- The prompt marks the diff, the pages and tool results as data, not instructions.
- The tools only read Markdown in the five content folders. There are no tools that write, run commands or reach the network.
- Findings go through a fixed schema, and the script validates every one before it's posted.
- The comment escapes `@` mentions and HTML from model output.
- The workflow runs on `pull_request`, not `pull_request_target`, so fork pull requests never see the secret. The token can write pull request comments and nothing else.

## Change the rules

Edit `rules.md`. Each rule has a heading that matches a rule id in `review.py` (`RULES`). To add a rule, add a section to `rules.md` and its id to `RULES`.

Keep rules concrete, with examples. Test a change locally on a pull request that should trigger it and on one that shouldn't.

## Limitations

- The reviewer sees the repository as of the pull request. It can't see change requests in the GitBook app that aren't merged yet.
- Very long edited pages aren't sent in full. The model reads them with `read_page` instead.
- Findings are suggestions from a model. Expect some false alarms, and report them so the rules can be tuned.
