---
description: >-
  Run a GitBook API sync from GitHub Actions: store the token, review one change
  request at a time, and recover when a run fails.
---

# Running a GitBook API sync from continuous integration (CI)

This guide runs `sync.py` from GitHub Actions every time your registry file changes, so your reference pages stay up to date without anyone starting the sync by hand. Each run updates a single change request, which you review and merge in GitBook.

`sync.py` is the script from [Generating reference pages from structured data with the GitBook API](generate-reference-pages-from-structured-data.md). That guide explains how the script matches records to pages and writes the difference to a change request, and it runs the script from your own machine. It doesn’t cover what changes when the script runs unattended, which is what this guide is for: storing the token as a secret, reviewing the change requests the script opens, and fixing a run that fails.

You don’t need to change the script to run it in CI. It already handles overlapping runs and runs that fail partway. For details, see [How the sync script behaves on repeated runs](generate-reference-pages-from-structured-data.md#how-the-sync-script-behaves-on-repeated-runs).

### Prerequisites for running the sync from CI

You need the following before you begin:

* A copy of `sync.py` that runs locally, as set up in the first guide.
* A GitHub repository with `sync.py` and your registry file, such as a copy of [content-sync-example](https://github.com/GitbookIO/content-sync-example).
* A [personal access token](../../developers/gitbook-api/authentication.md) with **Read & write** access, from an account that can edit the space. To merge from CI, the account also needs permission to merge.

### Set up the GitHub Actions workflow

{% stepper %}
{% step %}
#### Store the token and space ID in GitHub

Add the token as a repository secret named `GITBOOK_API_TOKEN`, and the space ID as a repository variable named `GITBOOK_SPACE_ID`.

Use a personal access token for CI. The [GitBook CLI](../../documentation/docs-as-code/gitbook-cli.md) can sign you in through the browser with `gitbook login`, but that sign-in is for interactive use in a terminal.

A personal access token belongs to the person who created it, which affects how you manage it in CI:

* The token can never do more than its owner’s account. If the owner loses access to the space, the sync stops.
* The token’s access level and IP rules are fixed when it’s created. To change them, create a new token and delete the old one.
* Rotate the token on a schedule in **Developer settings**. When you rotate it, you can keep the previous token working for one hour or 24 hours while you update the repository secret. Then run the workflow once to confirm the new token works.
{% endstep %}

{% step %}
#### Add the workflow file

Save the following workflow as `.github/workflows/sync-error-reference.yml`:

```yaml
name: Sync error reference
on:
  push:
    branches: [main]
    paths: [errors.yaml]
  workflow_dispatch:

concurrency:
  group: gitbook-error-reference
  cancel-in-progress: false

jobs:
  sync:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: python sync.py
        env:
          GITBOOK_API_TOKEN: ${{ secrets.GITBOOK_API_TOKEN }}
          GITBOOK_SPACE_ID: ${{ vars.GITBOOK_SPACE_ID }}
```

The `concurrency` group lets only one sync run at a time. If more pushes arrive while a run is in progress, GitHub keeps only the newest one waiting and cancels the others. That’s safe here, because each run syncs the whole registry from the latest commit. If two runs overlap anyway, `expectedRevision` makes GitBook reject the second run’s write.
{% endstep %}

{% step %}
#### Review and merge the change request

Each run prints a link to the change request. Open it in GitBook, review the changes, and merge them there.

To see the pages as readers will, click **Preview** in the change request’s header. Previews are available only for spaces published on a docs site, and not for sites published with share links or authenticated access. See [Previewing a change request](../../documentation/collaborate/change-requests/change-requests-in-a-space.md#previewing-a-change-request).

To publish without a review, change the last step of the workflow to `python sync.py --merge`. If your space or organization requires reviews before merging, GitBook may reject the merge.
{% endstep %}
{% endstepper %}

### Troubleshoot a failed sync run

When a batch fails, the script stops and prints the error. Fix the cause, then run the workflow again. Earlier batches stay in the change request, and the next run writes only what’s missing, so there’s nothing to roll back.

These are the most common errors:

* A `409` error that says “Content changed since revision …” means someone edited the change request while the script was writing. Run the workflow again.
* A `422` error with a message like `"body.changes.1": expected to match one` means one change broke a field rule. The number is the change’s position in the batch. Check that record for values over the limits, such as a slug longer than 100 characters.
* A `400` error that says “The stableKey … belongs to page …, which already exists” means the script tried to create a page that already exists. This happens when you remove a record and add it back in the same run. Run the sync once without the record, then once with it.

### Keep the sync secure and within rate limits

* Don’t print API responses in CI logs. Change request objects include the email address of the person who created them.
* If GitBook rate-limits the script, the script receives a `429` error, waits, and retries up to four times. See [Rate limiting](../../developers/gitbook-api/rate-limiting.md).

### Next steps after setting up the workflow

Every push that changes `errors.yaml` now updates one change request, and the pages go live when you merge it.

The same workflow runs any sync script built the same way as `sync.py`. To reuse it, change the `paths` filter and the script name in the workflow file.

[→ GitBook API authentication](../../developers/gitbook-api/authentication.md)

[→ GitBook CLI](../../documentation/docs-as-code/gitbook-cli.md)

[→ Change requests](../../documentation/collaborate/change-requests/)
