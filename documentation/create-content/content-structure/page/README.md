---
description: "Add pages, page groups or external links —\_and learn about the options you have on each page"
---

# Pages

A page is the place where you can add, edit and embed content. Pages always live inside a section, allowing you to group related content for the topics or areas you're covering.

When you publish your site, each section appears in your site's navigation, and the pages inside it all appear under that section.

### Table of contents

Create as many pages as you need in a section. They're all visible on the left sidebar of your screen in your section's table of contents. The table of contents appears in the same place on your published site, unless [you choose to hide it](./#page-options).

{% hint style="info" %}
**Section landing page**

The first page in your table of contents is always your section's landing page, even if it's hidden from the table of contents.
{% endhint %}

### Create a new page

1. Enter live edit mode or open a change request.
2. Click **Add new...** at the bottom of your table of contents.
3. Click **Page**.

Or hover between pages in the table of contents and click the **+** icon that appears.

In a section that’s locked for live edits, you can also click the **+** button beside **Pages**. GitBook opens a new change request with the new page ready to edit, so you don’t need to click **Edit** first.

You can also create and edit pages in a change request through the [GitBook API](https://gitbook.com/docs/developers/gitbook-api/api-reference/change-requests/change-request-content/apply-a-batch-of-content-changes-to-a-change-request).

<figure><img src="../../../.gitbook/assets/25_12_10_creating_content_content_structure_page@2x.png" alt="A GitBook screenshot showing an empty page listed in the table of contents"><figcaption><p>An empty page in GitBook. You can see it listed in the table of contents on the left-hand side.</p></figcaption></figure>

### New page option missing

{% hint style="warning" %}
If live edits are disabled for your section, create or edit a change request. In a change request, the **New page** button — which creates pages, page groups, and links — is available in the table of contents.

You might also lack the permissions to edit a page.
{% endhint %}

### Organizing your content

There are three ways to organize your content in the table of contents:

#### Pages

A page has a title, an optional description, and an area where you can write and add any kind of content.

Nest pages by dragging and dropping a page below another in the table of contents. Doing this creates a **subpage**.

If you add subpages to an empty parent page, GitBook automatically generates a 'contents' page with links to all the subpages in the published version of your docs.

{% hint style="info" %}
**Tip:** There's no limit to page nesting, but avoid more than three levels to keep your navigation simple.
{% endhint %}

When you change the title of a page, the page's slug (the part at the very end of the URL, such as `/hello-world`) also changes — unless you've manually set the page's slug previously.

A published page URL follows the navigation tree, not your Git Sync file layout. It includes the top-level section or group slug, every ancestor page or group slug, and the page's own slug.

For example, this Git Sync file layout:

```
content/
└── setup/
    └── install.md
```

Can have this navigation tree:

```
API
└── Guides
    └── Install
```

If the slugs are `api`, `guides`, and `install`, the published URL is `/api/guides/install`. The file path doesn't determine the URL.

To change the title, link title, or slug of a page:

1. Open the page's **Action menu** <picture><source srcset="../../../.gitbook/assets/25_01_10_actions_icon_dark.svg" media="(prefers-color-scheme: dark)"><img src="../../../.gitbook/assets/25_01_10_actions_icon_light.svg" alt="The Actions menu icon in GitBook"></picture>.
2. Click **Edit title & slug**.

#### Page link title

To give your page a longer SEO-friendly title while keeping a shorter title for your navigation entry and links, define a link title.

1. Open the page's **Action menu** <picture><source srcset="../../../.gitbook/assets/25_01_10_actions_icon_dark.svg" media="(prefers-color-scheme: dark)"><img src="../../../.gitbook/assets/25_01_10_actions_icon_light.svg" alt="The Actions menu icon in GitBook"></picture>.
2. Click **Edit title & slug**.
3. In the **Edit page** dialog, enable and define a link title for that page.

If you're using Git Sync, set the page link title in `SUMMARY.md` on the page link:

```markdown
# Table of contents

* [Page main title](page.md "Page link title")
```

{% hint style="info" %}
**Note:** Page link titles appear in the table of contents, the pagination buttons at the bottom of each page, and any relative links you add to that page.
{% endhint %}

Page link titles are optional — if you don't add one, the page uses its standard title.

#### Page groups

Page groups bring related pages together within a section's table of contents. You can add an icon to each page group.

Page groups can be collapsed and expanded in the table of contents, in both the GitBook app and your published site. Click the chevron to the right of a page group's title to collapse or expand it.

To have a page group start collapsed on your published site, open the group’s actions menu and turn on **Collapse by default**.

If you’re using Git Sync, add a new line and a level-two heading in `SUMMARY.md`:

{% code title="" lineNumbers="true" expandable="true" %}
```markdown
* [Other Page](other-page.md)

## Page Group

* [Page](page-group/page.md)
* [Another page](page-group/another-page.md)

***

* [Subsequent Pages](subsequent-pages.md)
```
{% endcode %}

Every top-level link after that heading belongs to the group until the next page-group heading or a `***` separator.

{% hint style="info" %}
Page groups organize pages within one section. Section groups organize sections in site navigation. They are different objects, even though both are called groups. See [section-group.md](../section-group.md "mention").
{% endhint %}

Create a page group by clicking **Add new...** > **Group** at the bottom of your table of contents.

Page groups live only at the **top level** of the table of contents — you can't nest page groups inside each other or nest them within other pages.

Page groups have a slug, and all pages within the group will be nested under that slug. When a user visits the URL for the page group, they'll be brought to the first page within that group.

{% hint style="warning" %}
Page-group slugs become part of every child page URL. Adding, renaming, or removing a page group changes child page URLs and breaks existing links unless you add redirects. See [site-redirects.md](../../../publish/site-redirects.md "mention").
{% endhint %}

To change the title, slug, or icon of a page group:

1. Click the **Action menu** icon <picture><source srcset="../../../.gitbook/assets/25_01_10_actions_icon_dark.svg" media="(prefers-color-scheme: dark)"><img src="../../../.gitbook/assets/25_01_10_actions_icon_light.svg" alt="The Actions menu icon in GitBook"></picture> next to the group title in the table of contents.
2. Click **Rename**.
3. Update the title, slug, or icon.

If you’re using Git Sync, put the icon before the group title in `SUMMARY.md`:

```md
## <i class="fa-book">:book:</i> Guides
```

{% hint style="info" %}
Deleting the icon from a heading in `SUMMARY.md` doesn’t remove it. Replace it with an emoji, or remove it in GitBook.
{% endhint %}

#### External links

Add links to your table of contents to take people directly to the linked content.

Create an external link by clicking **Add new...** > **External link** at the bottom of your table of contents.

### Page icons and emojis

To improve visibility for readers when skimming your table of contents, add an optional icon or emoji to individual pages. The icon or emoji appears in the table of contents, and next to the title at the top of the page.

To add an icon or emoji, click the **Add icon** button when hovering over the page title, or the emoji button to the left of the title.

### Page options

In the **Page options** menu, customize the look and feel of a selected page within a section and control its visibility.

#### Layout

Open the **Page options** <picture><source srcset="../../../.gitbook/assets/25_01_10_options_icon_dark.svg" media="(prefers-color-scheme: dark)"><img src="../../../.gitbook/assets/25_01_10_options_icon_light.svg" alt="The Page options menu icon in GitBook"></picture> menu or change a page's cover by hovering over the page title. The buttons appear just above the page title.

In the **Page options** side panel, choose how each page displays to visitors of your **published** content. There are three layout presets to choose from, or you can create a custom layout.

Each layout preset toggles the following parts of the page on or off:

* Page title
* Page description
* Table of contents
* Page outline
* Next/previous links
* Page metadata
* Tags

Tag a page with one or more tags from **Library** → **Tags**. Turn on **Show tags on page** to display them in the page header. Or pick one tag as the page's primary tag, which GitBook can show next to the page in the table of contents. Learn more in Tags.

Set your page's global width from this menu, too. Choosing **Wide** gives blocks such as tables, cards, and code blocks more space on the published page. Use this for eye-catching landing pages.

Use the **Anchor links** section to control whether the published page shows link icons next to headings and other linkable blocks. Turn **Show anchor links** on to show them, or off to hide them. Readers use these icons to copy a link to a specific part of the page — see [Anchor links](../../blocks/heading.md#anchor-links).

#### Visibility

Choose which pages to show or hide in your published documentation, and whether each page appears in your site's search and in search engines.

To hide a page or group of pages from your site's table of contents:

1. Open the page's **Action menu** <picture><source srcset="../../../.gitbook/assets/25_01_10_actions_icon_dark.svg" media="(prefers-color-scheme: dark)"><img src="../../../.gitbook/assets/25_01_10_actions_icon_light.svg" alt="The Actions menu icon in GitBook"></picture>.
2. Toggle **Hide page**.

Hidden pages are only hidden from the published table of contents. They remain available through the site's MCP server and in `llms-full.txt`.

If you're using Git Sync, hidden pages include the following front matter in the Markdown file:

<pre class="language-markdown" data-title="page.md"><code class="lang-markdown">---
hidden: true
<strong>---
</strong></code></pre>

{% hint style="warning" %}
Hiding **Page title** or **Page description** only hides the page header in published content. It doesn't remove headings inside the page body. Learn more about heading levels in Headings.
{% endhint %}

#### Expand sub-pages

By default, the published table of contents shows a page's sub-pages only while a reader is on that page or one of its sub-pages. To show them from the start, so readers see what a section contains without opening it:

1. Open **Page options → Visibility**.
2. Turn on **Expand sub-pages**.
3. Publish your changes.

Readers can still collapse the page in the table of contents. Page groups are already expanded by default.

If you're using Git Sync, the setting is stored in the page front matter:

<pre class="language-markdown" data-title="page.md"><code class="lang-markdown">---
expanded: true
<strong>---
</strong></code></pre>

#### Search keywords

Search keywords are extra terms that help readers find a page in your site’s search. Add the words readers type that don’t appear in the page’s title or text, such as an old product name, a synonym, or an abbreviation.

To add keywords to a page:

1. Open **Page options → Visibility**.
2. In **Search keywords**, add each keyword.
3. Publish your changes.

Keywords take effect after you publish. You can add up to 20 keywords per page.

Keywords match exactly as you write them, so version numbers (`v2.1`), dotted names (`config.json`), and camelCase names (`getUserById`) work as typed. A keyword raises a page in the results for that search, but it doesn’t count as a title match. A page whose title matches the search exactly still ranks first.

Published pages also include their keywords in the page metadata.

{% hint style="info" %}
If a reader reports that searching for a term doesn’t find the right page, add that term as a keyword on the page. To find which searches need keywords, use the [Search report](../../../analytics/insights/traffic.md#search) in Insights.
{% endhint %}

If you’re using Git Sync, keywords are stored in the page front matter:

<pre class="language-markdown" data-title="page.md"><code class="lang-markdown">---
keywords:
  - v2.1
  - getUserById
  - API token
<strong>---
</strong></code></pre>

You can also set keywords through page updates in [gitbook-mcp.md](../../../docs-as-code/gitbook-mcp.md "mention"), so agents can add them for you. GitBook Agent can read the Search report and add keywords based on what it finds.

#### Metadata (SEO)

Use **Page options → Metadata** to control how search engines understand relationships between similar pages (for example: documentation versions or content variants).

* **Canonical URL**: the preferred (authoritative) URL for this page. Search engines treat it as the 'source of truth'. Use it when multiple URLs show the same content.
* **Alternate URLs**: other URLs for the same content in another variant. For example, another version or language. They help search engines group variants instead of treating them as duplicates.

Both fields support selecting another GitBook page (recommended) or entering an external URL.

{% hint style="info" %}
A common pattern for versioned docs is to set older pages to be canonical to the latest equivalent page (for example, `1.0` → `2.0`), and then list older versions as alternates on the latest page.
{% endhint %}

#### Moving pages between sections

GitBook doesn't currently support moving individual pages between sections in the app. To move a page's content to another section:

* **Copy and paste** — select the page's content with the `Esc` key, then copy and paste it into the destination. Some blocks may need reconfiguring; comments and page history aren't copied, and images need re-uploading in the new section.
* **Use Git Sync** — if both sections sync with repositories, copy the files between repositories and add the page titles to the destination's `SUMMARY.md`. See [Git Sync](../../../docs-as-code/git-sync/).

### Page covers

Set a page cover for each page of your documentation. Hover over the page title and click **Add cover** <picture><source srcset="../../../.gitbook/assets/25_01_10_image_icon_dark.svg" media="(prefers-color-scheme: dark)"><img src="../../../.gitbook/assets/25_01_10_image_icon_light.svg" alt="The Page cover icon in GitBook"></picture> above it. GitBook adds a default cover immediately. The ideal cover image size is 1990 × 480 pixels — covers are locked to this aspect ratio, so the proportions are maintained across screen sizes.

To change the cover, hover over it and click **Cover options**. From here, you can:

* **Change the cover image**
  1. Click **Change image**.
  2. Choose **Set light mode cover**, **Set dark mode cover**, or **Set cover applied on both**.
  3. Choose or upload an image. The ideal size is 1990 × 480 pixels.
* **Reposition the cover image**
  1. Click **Reposition**.
  2. Drag the image into place and click **Save**.
*   **Choose a placement**

    Under **Placement**, choose how the cover sits on the page:

    * **Default** — the cover spans the width of your content.
    * **Full width** — the cover spans the full width of the screen.
    * **Background** — the cover sits behind the page title and description. Use **Background** → **Text color** to show the title and description in **Black** (the default) or **White**, so they stay readable on your image.
*   **Add a mask**

    Under **Mask**, choose **Radial** to apply a radial mask to the cover, or **None** (the default) to show the image without one.
*   **Remove the cover image**

    Click **Remove cover**.
