---
description: Set up site redirects to route traffic to content anywhere on your site
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# Site redirects

Redirects are commonly used when you are migrating your documentation from one provider to another — like when you just moved docs to GitBook. Broken links can impact SEO so we recommend setting up redirects where needed.

In addition to [automatic redirects created by GitBook](site-redirects.md#about-automatic-redirects), you can create a redirect from any path in your site’s domain. GitBook can also suggest redirects for the URLs on your site that visitors reach but that return a 404. See [broken-links.md](../analytics/broken-links.md "mention").

Redirects can be created as either **Live** or **Draft**. Draft redirects allow you to prepare and review redirect rules before publishing them. Drafts do not affect your live site until they are enabled.

<figure><img src="../.gitbook/assets/26_01_06_redirects@2x.png" alt="A GitBook screenshot showing site redirects"><figcaption><p>Site redirects are useful when migrating documentation or restructuring content to avoid broken links, which can impact SEO.</p></figcaption></figure>

## Managing redirects on your site

To get started, open your site’s **Settings** in the site sidebar, then click **Redirects**.

### Creating redirects

Click **Add redirect** and select the **Manual** option.

Fill in the **source path** — the URL slug you want to redirect — and the **destination** content you want visitors to be sent to. You can select any section, variant, or page on your site.

Selecting a page stores the destination as a page reference, which keeps resolving to that page even after you move it in your site structure. Entering a URL path instead matches that path exactly, so the redirect breaks if the page moves and its path changes. Select the page where you can.

### Choose a redirect status

When you create or edit a redirect, choose its HTTP status:

* **Temporary (307)** tells browsers and search engines that the destination might change. Use it for a temporary move.
* **Permanent (308)** tells browsers and search engines that the source URL has moved permanently. Use it when you don't plan to restore the old URL.

Both status codes preserve the request method and body when redirecting.

GitBook sends the 308 for a permanent redirect only to unauthenticated views of live public content, which includes search engines and anonymous visitors, so the redirect counts for SEO. Requests from the GitBook app, previews, and visitor-authenticated sessions receive a 307 instead, which avoids unintended local caching.

Click **Enable redirect** to immediately enable the redirect.

If you want to create the redirect without making it live yet, click **Save as draft** instead. Draft redirects appear in the **Draft** tab and can be enabled later.

You can also create **wildcard redirects** by adding \* at the end of the source path, for example:

* /docs/\* to match everything under /docs/
* /changelog\* to match paths that start with /changelog

When your source path includes a wildcard (\*), you can enable **Replace wildcard with matched text**.

* **On:** the part matched by \* is appended to the destination path.
  * Example: source /docs/\* → destination /help\
    /docs/install redirects to /help/install
* **Off:** all matched URLs redirect to the same fixed destination.
  * Example: source /docs/\* → destination /help\
    /docs/install redirects to /help

If you want to add another redirect to the same page, toggle **Add another redirect** before clicking **Enable redirect** or **Save as draft**.

When you add the redirect, the modal will remain open with the destination content set to your previous selection so you can quickly add another source path.

{% hint style="warning" %}
**Note:** GitBook resolves published URLs case-insensitively, so two redirects that differ only in capitalization are treated as the same path. If you're migrating from a platform that uses case-sensitive URLs, you may need to consolidate redirects before importing.
{% endhint %}

### Editing redirects

To edit a redirect, click the **Edit** icon next to it in the list. Update the redirect and click **Enable redirect** to publish your changes.

If the redirect is currently a **draft**, you can also publish it directly from the edit modal by clicking **Enable redirect**.

### Enabling draft redirects

Draft redirects appear in the **Draft** tab of the redirects table.

You can publish a draft redirect in two ways:

* Open the redirect and click **Enable redirect** in the edit modal.
* Use the **toggle in the table** to enable the redirect directly.

Once enabled, the redirect moves to the **Live** tab and immediately starts routing visitors.

### Import redirects from a CSV

Click **Add redirect** and choose **Upload CSV**.

Upload a CSV with the columns `source`, `destination`, and optional `intent`.

* `source` is the path you want to redirect, for example /docs/site-redirects
* `destination` can be:
  * a specific page, using the page’s app URL as shown in the screenshot below
  * an external URL
  * empty, depending on the intent
* `intent` can be:
  * `live`, left blank, or omitted entirely, to create, update, or remove a live redirect
  * `draft` to create, update, or remove a draft redirect
  * `publish` to publish an existing draft redirect to live. With `publish`, `destination` must be empty.

<div data-with-frame="true"><figure><img src="https://1050631731-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FNkEGS7hzeqa35sMXQZ4X%2Fuploads%2Fgit-blob-1811bdc6a92d7e88fd724f3249aaae4a9350f1c0%2Fimage.png?alt=media" alt=""><figcaption><p>You can find the GitBook app URL for a page in this menu</p></figcaption></figure></div>

An app URL stores the destination as a page reference, with the same advantage over a fixed path described in [Creating redirects](site-redirects.md#creating-redirects).

You can import up to 100,000 redirects at once, and a site can have up to 100,000 redirects.

If your CSV includes duplicate source values, only the first row is processed. The import runs as an upsert: existing redirects with the same source are updated, and new redirects are created for sources that don’t exist yet.

If any rows fail, an error CSV is available from the bottom-right toast. It includes source, destination, and a short explanation of each error so you can fix those rows, delete the errors column, and re-import.

## About automatic redirects

Whenever pages are moved or renamed, their canonical URL changes with them. To keep your content accessible, GitBook automatically creates an [HTTP 307](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/307) redirect from the old URL to the new one.

When someone opens a URL, GitBook checks it in this order:

1. A page that exists at that URL.
2. Site redirects set up in your site's settings.
3. Space redirects: the automatic redirects created when pages are moved or renamed, and Git Sync redirects defined in your repository's `.gitbook.yaml` file.

A page that exists at a URL always takes priority, so no redirect can override it. A site redirect takes priority over automatic and Git Sync redirects for the same URL. If a site redirect points back to the same URL, or to content the visitor can't access, GitBook ignores it and moves on to step 3.
