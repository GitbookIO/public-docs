---
description: See a preview of your content when making a pull request in GitHub
---

# GitHub pull request preview

When you submit a pull request (PR) to a GitHub branch that has been synced to a GitBook section, you can preview the content before merging. This allows you to check the impact of changes before merging them.

You can use this feature to have a final layer of checks before merging a PR, allowing you to see your changes in a non-production environment before merging it into your synced branch.

### How to access preview links

This behavior works out of the box, provided you have given the [GitBook GitHub app](https://github.com/apps/gitbook-com) the necessary read-only permissions to PRs.

For every PR created using a target branch synced with a GitBook section, you’ll see a status added to the PR with a unique preview URL. Clicking the **Details** link on the status will take you to the preview URL for your content. You can then make sure the content is as expected before merging the PR.

{% hint style="info" %}
Preview links are only accessible by users with a GitBook account.
{% endhint %}

### Git Sync pull request status checks

Git Sync uses `GitBook / Changes` and `GitBook / Preview` status checks for GitHub pull requests and GitLab merge requests. These checks replace legacy per-space checks such as `GitBook (./docs/your-space)`.

The checks have different destinations:

* `GitBook / Changes` links to the diff of the proposed changes in GitBook.
* `GitBook / Preview` links to the published-site preview with the proposed changes applied.

When a pull request changes an OpenAPI spec listed in `gitbook-docs.yaml`, both checks include it: the preview uses the new version of the spec, and the changes list the operations and schemas it adds, removes, or edits. See [Sync OpenAPI specs with Git](../../create-content/openapi/sync-openapi-specs-with-git.md#preview-spec-changes-in-pull-requests).

If your synced site uses a subdirectory, its path stays in the check name. For example, the Changes check for `./docs` is `GitBook / Changes (./docs)`.

If branch protection, merge rules, or other tooling references a legacy check name, update it to the new name. Legacy checks no longer report, so a required legacy check might block merges. Open pull requests and merge requests get the new checks when they’re next updated. If nothing references the legacy names, you don’t need to do anything.

### Security considerations

For security reasons, by default GitBook doesn’t currently generate previews for PRs opened from forks of your repository. Because the content of the PR preview is accessible under your own domain, whether on `.gitbook.io` or your custom domain, a user could generate malicious content in a fork of your public repository and have it served under your name.

We allow users to explicitly configure this through an option in the Git Sync settings.

### FAQ

#### Why can’t I see a preview of my GitBook documentation in my pull request?

Common causes:

* **Your site isn’t published.** PR preview URLs are served from your published docs site (on `.gitbook.io` or your custom domain).
* **Your site is behind authenticated access.** Git Sync PR previews aren’t available for sites published behind [authenticated access](../../publish/site-audience/authenticated-access/).
