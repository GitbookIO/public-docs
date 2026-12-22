---
description: Learn how to automate the update of your OpenAPI specification in GitBook
---

# Integrating with CI/CD

GitBook can work with any CI/CD pipeline you already have for managing your OpenAPI specification. By using the GitBook CLI, you can automate updates to your API reference, and preview a new version on your site before it goes live.

{% hint style="info" %}
If your spec is a file in the repository your site syncs with, you may not need a pipeline: list it in `gitbook-docs.yaml` and Git Sync imports and previews it for you. See [Sync OpenAPI specs with Git](../sync-openapi-specs-with-git.md). Use CI/CD when your build generates the spec, or when it lives in another repository.
{% endhint %}

### Upload a specification file

If your OpenAPI spec is generated during your CI process, you can upload it directly from your build environment:

```bash
# Set your GitBook API token as an environment variable
export GITBOOK_TOKEN=<api-token>

gitbook openapi publish \
  --spec spec_name \
  --organization organization_id \
  example.openapi.yaml
```

### Set a new source URL or trigger a refresh

If your OpenAPI specification is hosted at a URL, GitBook automatically checks for updates. To force an update (for example, after a release), run:

```bash
# Set your GitBook API token as an environment variable
export GITBOOK_TOKEN=<api-token>

gitbook openapi publish \
  --spec spec_name \
  --organization organization_id \
  https://api.example.com/openapi.yaml
```

### Preview a spec before you publish it

Add `--preview` and `--site` to check a new version on your site without publishing it:

```bash
export GITBOOK_TOKEN=<api-token>

gitbook openapi publish \
  --spec spec_name \
  --organization organization_id \
  --preview \
  --site site_id \
  example.openapi.yaml
```

GitBook processes the file as a preview version, which never replaces the live one, and creates a preview of your site that uses it. The command waits for processing to finish, then prints two links:

* **Review the changes in GitBook** lists the operations and schemas the new version adds, removes, or edits, and the fields an edit changed.
* **Preview the site** opens your site with the new version, so you can check the generated reference pages as readers will see them.

Your site's ID starts with `site_` and appears in the site's URL in the app. `--preview` takes a file, not a URL.

If the slug doesn't exist in your organization yet, GitBook creates a spec that only your site's previews use. It isn't live until you publish it.

### Update your spec with GitHub Actions

If you’re setting up a workflow to publish your OpenAPI spec, complete these steps in your repository:

1. In your repo, go to “Settings → Secrets and variables → Actions”.
2. Add a secret: `GITBOOK_TOKEN` (your GitBook API token).
3. Add variables (or hardcode them in the workflow):
   * `GITBOOK_SPEC_NAME` → your spec’s name in GitBook
   * `GITBOOK_ORGANIZATION_ID` → your GitBook organization ID
4. Save the workflow file as `.github/workflows/gitbook-openapi-publish.yml`.
5. Push changes to “main” (or run the workflow manually).

You can then use this action to update your spec:

{% code title=".github/workflows/gitbook-openapi-publish.yml" %}
```yaml
name: Publish OpenAPI to GitBook

on:
  push:
    branches: [ "main" ]
    paths:
      - "**/*.yaml"
      - "**/*.yml"
      - "**/*.json"
  workflow_dispatch:

jobs:
  publish:
    runs-on: ubuntu-latest
    env:
      # Required secret
      GITBOOK_TOKEN: ${{ secrets.GITBOOK_TOKEN }}
      # Prefer repo/org variables; fallback to inline strings if you like
      GITBOOK_SPEC_NAME: ${{ vars.GITBOOK_SPEC_NAME }}
      GITBOOK_ORGANIZATION_ID: ${{ vars.GITBOOK_ORGANIZATION_ID }}

    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Publish spec file to GitBook
        run: |
          npx -y @gitbook/cli@latest openapi publish \
            --spec "$GITBOOK_SPEC_NAME" \
            --organization "$GITBOOK_ORGANIZATION_ID" \
            <path_to_spec>
```
{% endcode %}

### Preview your spec in pull requests with GitHub Actions

To review API changes with the code that makes them, preview the spec on every pull request, and publish it when the pull request is merged. This workflow writes the preview links to the job summary of the pull request's checks:

{% code title=".github/workflows/gitbook-openapi.yml" %}
```yaml
name: OpenAPI docs

on:
  pull_request:
    paths:
      - "openapi.yaml"
  push:
    branches: [ "main" ]
    paths:
      - "openapi.yaml"

jobs:
  openapi:
    runs-on: ubuntu-latest
    env:
      GITBOOK_TOKEN: ${{ secrets.GITBOOK_TOKEN }}
      GITBOOK_SPEC_NAME: ${{ vars.GITBOOK_SPEC_NAME }}
      GITBOOK_ORGANIZATION_ID: ${{ vars.GITBOOK_ORGANIZATION_ID }}
      GITBOOK_SITE_ID: ${{ vars.GITBOOK_SITE_ID }}

    steps:
      - uses: actions/checkout@v4

      # Replace this step with however your build generates the spec.
      - name: Build the spec
        run: echo "openapi.yaml is committed"

      - name: Preview the spec on the site
        if: github.event_name == 'pull_request'
        run: |
          npx -y @gitbook/cli@latest openapi publish \
            --spec "$GITBOOK_SPEC_NAME" \
            --organization "$GITBOOK_ORGANIZATION_ID" \
            --preview \
            --site "$GITBOOK_SITE_ID" \
            openapi.yaml | tee -a "$GITHUB_STEP_SUMMARY"

      - name: Publish the spec
        if: github.event_name == 'push'
        run: |
          npx -y @gitbook/cli@latest openapi publish \
            --spec "$GITBOOK_SPEC_NAME" \
            --organization "$GITBOOK_ORGANIZATION_ID" \
            openapi.yaml
```
{% endcode %}

Pull requests from forks don't get repository secrets, so the preview step only runs for branches in your repository.

### Build your own tooling with the API

The CLI calls two [GitBook API](https://gitbook.com/docs/developers/gitbook-api/api-reference) operations, which you can call from your own tools:

1. `createOpenAPISpecVersion` (`POST /orgs/{organizationId}/sites/{siteId}/openapi/{specSlug}/versions`) processes a file into a preview version. It responds `202` with a `Retry-After` header while the file is processing: send the same request again to keep waiting.
2. `createSiteRevision` (`POST /orgs/{organizationId}/sites/{siteId}/revisions`) creates a preview of the site with that version, passed as `{ "openapi": { "<slug>": "<version-id>" } }`. Its `urls.preview` opens the preview, and `urls.app` opens the changes in GitBook.
