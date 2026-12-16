---
description: Collaborate on content edits through change requests
---

# Change requests

A change request is a copy of your main content. It's based on the concept of branching, and feels familiar to anyone who uses pull requests in GitHub or merge requests in GitLab.

In a change request, you can edit, update, and delete content, request reviews on your changes, then merge them back into your main version.

To browse and manage open change requests across your site, see the [Change requests screen](change-requests-screen.md).

<figure><img src="../../.gitbook/assets/25_12_10_collaboration_change_requests@2x.png" alt="A GitBook screenshot showing the change requests panel"><figcaption><p>Edit your content through change requests.</p></figcaption></figure>

### Review changes in diff view <a href="#diff-mode" id="diff-mode"></a>

Open the **Changes** tab to review edits in a change request. You can review all pages in context, or focus on changed pages only.

The change request’s header shows how much it changes, Git-style: the number of additions, modifications, and deletions, such as **+12 Δ3 −6**, with a colored bar showing the share of each. Reviewers can tell a typo fix from a full rewrite before they open the changes.

While you review, the sidebar tracks your progress as **N / M viewed**. Tick **Viewed** on each page once you’ve reviewed it.

At the bottom of the editor, the floating diff navigator lets you jump between changed blocks, continue to the next page with diffs, and finish the review from the last change with the available review actions.

{% hint style="info" %}
By default, changes are shown in a "split-view". The left side shows the 'before' version of the page, and the right side shows the 'after' version. If you prefer to view changes inline in a single-column layout, click the diff-mode button at the top-right of the Table of contents panel.
{% endhint %}

### Create and merge a change request

{% stepper %}
{% step %}
### Open a change request

To edit content, open a change request. You can open one in a few ways:

* Click **Edit** in the top right corner of a section.
* Ask GitBook Agent to create one on your behalf.
* GitBook Agent may create one automatically when it detects a documentation gap.

If you open one manually, GitBook creates the change request and opens it in the editor.
{% endstep %}

{% step %}
### Make your changes

Edit content directly in the editor, or work with GitBook Agent.

Review your changes before you move on. You can keep editing until you're ready to request a review.
{% endstep %}

{% step %}
### Request a review

Open the **Overview** tab, then tag one or more reviewers.

Reviewers can approve your changes, leave comments, or request more edits. If you don't tag anyone, everyone with reviewer permissions in the section is notified. If the section has no reviewers, editors and admins are notified instead.

If someone requests changes, update the change request before you merge it. You can also ask GitBook Agent to review the change request.
{% endstep %}

{% step %}
### Merge

Once the change request is approved, open the **Overview** tab and click **Merge**.

GitBook applies the changes to your live docs immediately. If your section uses merge rules, GitBook checks them before merging.

If something still blocks the merge, you can [turn on auto-merge](./#turn-on-auto-merge).

To undo a merge, [revert the change request](./#revert-a-merged-change-request).
{% endstep %}
{% endstepper %}

### Turn on auto-merge

When a review, a [merge rule](../merge-rules.md), or an open comment still blocks a change request, click **Enable auto-merge** in the merge status panel. GitBook merges the change request once its merge rules pass and its discussions are resolved.

Auto-merge is stricter than merging by hand. It never bypasses a merge rule, and it waits for open discussions, requested changes, and any Git Sync that’s running. The merge status panel and the header tooltip show what auto-merge is still waiting on.

GitBook turns auto-merge off, and notifies the person who turned it on, when:

* Someone else edits the change request.
* The change request has conflicts or is closed.
* The section’s merge rules change.
* A Git Sync import starts.

To turn it off yourself, click **Turn off** in the merge status panel.

### Revert a merged change request

Open the merged change request and click **Revert** in its header. GitBook opens a new draft change request that puts the changed pages back as they were before the merge. Review the draft, then merge it to apply the revert.

You can revert a merged change request once. After that, **Revert** becomes a link to the revert.

You can’t revert a change request when:

* It changed anything other than the content of existing pages, such as adding, moving, or deleting a page.
* It changed more than 100 pages.
* One of its pages has since been edited, moved, or deleted, or had its visibility changed.

In these cases, **Revert** is disabled and its tooltip gives the reason. To return the whole space to an earlier version instead, use [version history](../../create-content/version-control.md).

### Working with change requests

<table data-card-size="large" data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Change request screen</strong></td><td>View and manage change requests across your entire organization</td><td><a href="change-requests-screen.md">change-requests-screen.md</a></td></tr><tr><td><strong>Change requests in a space</strong></td><td>Create and review change requests in a single space</td><td><a href="change-requests-in-a-space.md">change-requests-in-a-space.md</a></td></tr></tbody></table>
