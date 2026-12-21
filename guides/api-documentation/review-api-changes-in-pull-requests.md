---
description: >-
  Keep your OpenAPI spec in your repository, and review how every API change
  looks in your docs before it ships.
---

# Review API changes in pull requests

Most API docs go stale the same way: the API changes in a pull request, the spec is updated somewhere else, later, by someone else, and the reference catches up after release, if at all. Reviewers approve code without seeing what it does to the docs, and readers find out first.

This guide sets up a workflow where the spec changes in the same pull request as the code, and the pull request shows its effect on your docs:

* A **Changes** check lists the operations and schemas the pull request adds, removes, or edits.
* A **Preview** check opens your site with the new spec, so you can read the generated reference pages before they're live.
* Merging the pull request updates your published API reference. Nothing to copy, upload, or remember.

### Before you start

You need:

* A GitBook site that syncs with your repository through [site-wide Git Sync](https://app.gitbook.com/s/NkEGS7hzeqa35sMXQZ4X/docs-as-code/git-sync/monorepos), with a `gitbook-docs.yaml` in its Project directory.
* Your OpenAPI spec as a single YAML or JSON file. If it's split across several files with `$ref`s between them, bundle it first, for example with `redocly bundle`, and commit the bundled file.

{% hint style="info" %}
If your build generates the spec, or it lives in another repository, follow [Integrating with CI/CD](https://app.gitbook.com/s/NkEGS7hzeqa35sMXQZ4X/create-content/openapi/guides/support-for-ci-cd-with-api-blocks) instead. `gitbook openapi publish --preview` gives your pull requests the same preview and changes links.
{% endhint %}

### Set up the workflow

{% stepper %}
{% step %}
**Put the spec in your repository**

Commit the spec inside your site's Project directory, for example at `openapi/petstore.yaml` next to `gitbook-docs.yaml`. In a monorepo, the Project directory can be the root of the repository, so the spec can sit next to the code that serves the API.
{% endstep %}

{% step %}
**List it in gitbook-docs.yaml**

Add an `openapi` map with a slug for the spec and its path, relative to `gitbook-docs.yaml`:

{% code title="gitbook-docs.yaml" %}
```yaml
openapi:
  petstore: ./openapi/petstore.yaml
```
{% endcode %}

Pick a slug your organization doesn't already use. If you already added this spec to GitBook by hand, delete it there first, or the sync fails because the slug is taken.

Commit and push to your synced branch. Once the commit syncs, the spec appears with your organization's OpenAPI specs, with **Git Sync** as its source.
{% endstep %}

{% step %}
**Insert the reference in your docs**

In the section where your API reference belongs, [insert an OpenAPI Reference](https://app.gitbook.com/s/NkEGS7hzeqa35sMXQZ4X/create-content/openapi/insert-api-reference-in-your-docs) and choose the spec. GitBook generates a page per tag or per operation.

From now on, these pages follow the spec. Write your guides and descriptions around them, and don't edit the endpoint details by hand.
{% endstep %}

{% step %}
**Change the API in a pull request**

Open a pull request that changes the spec, for example adding an operation along with the code that implements it. Two checks appear on it:

* `GitBook / Changes` opens a list of what changed in your docs: the new operation, the schemas it uses, and any content changes in the same pull request.
* `GitBook / Preview` opens your site with the new version of the spec. Check the new page reads well, the examples make sense, and the request and response schemas are right.

Push more commits and both checks update. Your published reference doesn't change.
{% endstep %}

{% step %}
**Merge**

Merge the pull request. Git Sync imports the new version of the spec, and every page and block that uses it updates.
{% endstep %}
{% endstepper %}

### Make the review part of your process

* **Require the check.** In your branch protection rules or merge checks, require `GitBook / Changes`, so a pull request that breaks the spec can't merge. A spec GitBook can't process fails the check.
* **Ask the right reviewers.** Add your docs or developer experience team as code owners of the spec file, so API changes reach them with the code.
* **Write docs in the same pull request.** A new endpoint usually needs more than a reference page: a guide, a changelog entry, an updated tutorial. Put them in the same pull request, and the preview shows them together.

### Edit the spec in GitBook too

Git isn't the only way in. If someone uploads a new version of the spec in GitBook, or publishes one with the GitBook CLI, Git Sync writes the file back to your repository, so both stay the same. Deleting the spec in GitBook removes its entry and file from your repository, and removing the entry in your repository deletes the spec in GitBook.

To keep your repository the only place the spec changes, ask your team to change it through pull requests.

### Next steps

* [Sync OpenAPI specs with Git](https://app.gitbook.com/s/NkEGS7hzeqa35sMXQZ4X/create-content/openapi/sync-openapi-specs-with-git) covers every way a change syncs, the limits, and troubleshooting.
* [Structuring your API reference](https://app.gitbook.com/s/NkEGS7hzeqa35sMXQZ4X/create-content/openapi/guides/structuring-your-api-reference) explains how tags in your spec shape the generated pages.
* [Extensions reference](https://app.gitbook.com/s/NkEGS7hzeqa35sMXQZ4X/create-content/openapi/extensions-reference) lists the `x-` extensions that control how the reference looks, all from the spec.
