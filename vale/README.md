# Vale

Vale checks the writing in pull requests to this repository. It runs on every pull request to `main` as the **GitBook docs review / Lint** check, defined in `.github/workflows/docs-review.yml`. The check runs Vale with Sarah Dugan's GitBook rules and the Google package, and only on the Markdown pages the pull request changes. Lint is the first job in the GitBook docs review workflow, and more checks will be added to it later.

## What it checks

- **Google developer documentation style.** The `styles/Google` package, with the rules where GitBook differs turned off or changed in `.vale.ini`.
- **GitBook rules.** The files in `styles/GitBook` cover product names, hints, links, headings, word choices and other GitBook-specific rules.
- **Vocabulary.** `styles/config/vocabularies/GitBook/accept.txt` lists terms that spelling checks accept. `reject.txt` lists terms to flag.

Each rule has a level:

| Level | Result in the workflow |
| --- | --- |
| error | Fails the check. |
| warning | Appears in the job summary. Doesn't fail the check. |
| suggestion | Appears in the job summary. Doesn't fail the check. |

The workflow skips `SUMMARY.md`, files in hidden folders, `AGENTS.md` and this folder. If a pull request changes no other Markdown pages, the check passes.

## Read the results

Open the **GitBook docs review / Lint** check on the pull request and go to its summary. It shows the count for each level and a table of alerts with the file, line, rule and message. Errors and warnings also appear as annotations on the changed files.

## Run Vale locally

1. Install Vale. On macOS, run `brew install vale`. The workflow uses the version set in `VALE_VERSION` in `.github/workflows/docs-review.yml`.
2. From the root of the repository, run Vale on the pages you changed:

   ```bash
   vale --config vale/.vale.ini --output=JSON path/to/page.md > alerts.json
   ```

   Leave out `--output=JSON` to read the alerts in your terminal.
3. To get the same summary as the workflow, run:

   ```bash
   python3 vale/summarize.py alerts.json
   ```

Vale exits with code 1 when it finds error-level alerts.

## Change the rules

- Rule files are YAML files in `styles/GitBook`. Change a rule's level with its `level:` key, or override it for a whole style in `.vale.ini`.
- Add accepted terms to `styles/config/vocabularies/GitBook/accept.txt`, one per line. Entries are regular expressions.
- Text between `{% %}` template tags is ignored.
