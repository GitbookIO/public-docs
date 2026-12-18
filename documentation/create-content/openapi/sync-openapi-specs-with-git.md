---
description: >-
  Keep your OpenAPI specs in your repository next to your code, and sync them to
  GitBook with site-wide Git Sync.
keywords:
  - swagger
  - git sync
  - gitbook-docs.yaml
---

# Sync OpenAPI specs with Git

If your OpenAPI spec lives in the same repository as your docs or your code, you can let Git Sync manage it. List the spec in your site's `gitbook-docs.yaml`, and GitBook imports it on every commit, previews it in pull requests, and writes changes made in GitBook back to the repository.

Your repository stays the source of truth for your API, and your API reference updates when your code does, with no extra pipeline to maintain.

{% hint style="info" %}
OpenAPI specs sync with [site-wide Git Sync](../../docs-as-code/git-sync/monorepos.md), where `gitbook-docs.yaml` configures your site. Spaces that sync on their own don't sync specs.
{% endhint %}

### List your specs in gitbook-docs.yaml

Add an `openapi` map to the `gitbook-docs.yaml` at the root of your site's Project directory. Each entry is a slug, which names the spec in GitBook, and where its content comes from:

{% code title="gitbook-docs.yaml" %}
```yaml
$schema: https://api.gitbook.com/gitbook-docs.yaml
site:
  title: Acme Documentation
  structure:
    # ...
openapi:
  petstore: ./openapi/petstore.yaml
  orders: https://api.example.com/openapi.json
```
{% endcode %}

* **A path** points to a YAML or JSON file in your repository, relative to `gitbook-docs.yaml`. The file must be inside the Project directory. GitBook imports it each time it changes.
* **A URL** starting with `http://` or `https://` is fetched by GitBook, like a spec [added from a URL](add-an-openapi-specification.md#update-your-specification). GitBook checks it for updates every 6 hours.

Slugs use letters, numbers and hyphens, such as `petstore` or `orders-v2`. You can list up to 500 specs.

Once the commit is synced, each spec appears with your organization's other OpenAPI specs, with **Git Sync** as its source. [Insert it in your docs](insert-api-reference-in-your-docs.md) like any other spec. The pages GitBook generates update each time the spec changes.

### Specs synced from Git belong to the site

A spec listed in `gitbook-docs.yaml` belongs to your site:

* Only members of the site can change or delete it.
* Any site in your organization can still insert it.
* A slug that your organization or another site already uses can't be listed. The sync fails with an error naming the slug, and nothing in that commit is imported, content included, until you pick another slug.

Only the specs you list are synced. Your organization's other specs, and specs added to the site in GitBook, stay out of your repository.

### What syncs in each direction

Git Sync keeps your repository and GitBook in step in both directions.

| You change                                                   | What happens                                                                                                                                                  |
| ------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| The spec file in your repository                             | GitBook imports and processes the new version. API reference pages that use it update.                                                                        |
| An entry in `gitbook-docs.yaml`                              | Adding an entry creates the spec. Changing its path or URL switches its source.                                                                               |
| Remove an entry from `gitbook-docs.yaml`                     | GitBook deletes the spec.                                                                                                                                     |
| Upload a new version in GitBook, or publish one from the CLI | Git Sync writes the file to its path in your repository.                                                                                                      |
| Switch the spec to a URL in GitBook                          | Git Sync replaces the entry with the URL.                                                                                                                     |
| Switch a URL spec to a file in GitBook                       | Git Sync writes the file to your repository, under `openapi/` next to `gitbook-docs.yaml`, and updates the entry to point to it.                              |
| Delete the spec in GitBook                                   | Git Sync removes its entry from `gitbook-docs.yaml` and deletes its file from your repository.                                                               |

{% hint style="warning" %}
Deleting a spec in either place deletes it in the other. Pages that use the spec can no longer show it. To stop syncing a spec without deleting it, keep its entry and stop changing the file.
{% endhint %}

Spec files stored with [Git LFS](https://git-lfs.com/) are read and written through LFS.

### Preview spec changes in pull requests

When a pull request changes a listed spec, GitBook processes the new version for the [pull request preview](../../docs-as-code/git-sync/github-pull-request-preview.md) without changing your published API reference:

* `GitBook / Preview` opens your site with the new version of the spec, so you can check the generated reference pages as readers will see them.
* `GitBook / Changes` lists what changed in the spec, alongside the content changes: the operations and schemas added, removed or edited, and the fields an edit changed.

Your API reference only changes once the pull request is merged and the commit syncs.

A spec file that a pull request lists but doesn't contain fails the preview, like it fails the sync.

### Limits

* **Specs split across several files.** GitBook imports the file you list. References to other files in your repository, such as `$ref: ./schemas/user.yaml`, aren't resolved yet. Bundle the spec into one file before you commit it, for example with [Redocly CLI](https://redocly.com/docs/cli/commands/bundle) or a CI step, and list the bundled file. References to absolute URLs, such as `https://example.com/schemas.yaml`, are fetched.
* **File types.** Paths must end in `.yaml`, `.yml` or `.json`.

### Troubleshooting

<details>

<summary>The sync fails with "already belongs to the organization"</summary>

Your organization already has a spec with that slug, added in GitBook or from the CLI. Use another slug in `gitbook-docs.yaml`. To move the existing spec to Git, delete it in GitBook first, then list it under the same slug.

</details>

<details>

<summary>My API reference didn't update after I changed a referenced file</summary>

GitBook only imports the file listed in `gitbook-docs.yaml`. If your spec is split across files, bundle it into the listed file. See [Limits](#limits).

</details>

<details>

<summary>A commit from GitBook changed my spec file</summary>

Someone uploaded a new version of the spec in GitBook or published one from the CLI. GitBook writes it to the repository so both stay the same. To make the repository the only place you change the spec, update it only through commits, and publish from CI with `--preview` (see [Integrating with CI/CD](guides/support-for-ci-cd-with-api-blocks.md)).

</details>
