---
description: Learn how to navigate GitBook
hidden: true
---

# GitBook UI

GitBook is organized around your docs sites. You start at your organization **Home**, open a site to work on its content, and edit pages inside sections. This page walks through each part of the interface.

### Home

<div data-with-frame="true"><figure><img src="../.gitbook/assets/25_12_10_gitbook_ui_1.png" alt=""><figcaption><p>Your organization Home gives you access to sites, content, and organization controls.</p></figcaption></figure></div>

When you open GitBook, you land on your organization **Home**: every docs site in your organization, in one place. From here you can open a site, create a new one, or adjust organization-wide settings. Home contains:

* **Switcher**\
  Get back to **Home** from anywhere using the switcher at the top of the sidebar. If you're part of multiple organizations, see and switch between them here, or create a new organization.
* **Notifications**\
  When you're tagged in a comment or conversation, or when there is important activity in a section you're working in, you get a [notification](../collaborate/notifications.md) to show you what's new.
* **Ask or search**\
  Powered by [GitBook Agent](../create-content/searching-your-content/gitbook-ai.md), ask questions in natural language, or search through the sites and content in your organization.
* **Sites list**\
  View every docs site in your organization. Click a site to open it.
* **Content**\
  Opens the [All content](../create-content/content-structure/all-content.md) screen, where you can browse, filter, and search content from every site, and content that isn't part of a site yet.
* **Spaces**\
  Spaces that aren't part of any site are listed at the bottom of the sidebar.
*   **Settings**\
    [Organization settings](../account-and-billing/organization-settings.md) and [account settings](../account-and-billing/account-settings.md) share one dedicated screen. It groups settings by **Account** and **Organization**.

    **Account** includes **General**, **Notifications**, **Organizations**, and **Developer tools**. **Organization** includes **General**, **Members**, **Merge rules**, **GitBook Agent**, **Integrations**, **OpenAPI**, **Translations**, **Invite links**, **Teams**, **Access**, and **Billing**. Click **Back to app** to return to your work.
* **Styleguides**\
  View every [style guide](../manage-your-site/site-structure/) in your organization and the sites that use it.
* **Trash**\
  Deleted sections appear in **Trash**. You can restore them for up to seven days — after that, they're permanently deleted.

### Site sidebar

Opening a site replaces the sidebar with that site's content and tools: the same structure visitors see on your published site. The site sidebar contains:

* **Site header**\
  Your site's name and publish status, along with **Preview** and **Publish** buttons.
* **Site tools**\
  **Overview**, **Change requests**, **Site structure**, **Customize**, **Extend**, and **Settings**, plus **Git Sync** and **Triage** where they apply. Each opens in the main view.
* **Analyze**\
  [**Traffic**](../analytics/insights/traffic.md), [**Agents & MCP**](../analytics/insights/agents-and-mcp.md), and [**AI Assistant**](../analytics/insights/ai-insights.md) reports.
* **Improve**\
  [**Style guide**](../create-content/styleguide/), [**Content gaps**](../analytics/content-gaps.md), and [**Broken links**](../analytics/broken-links.md).
*   **Content**\
    Your site's [sections](../manage-your-site/site-structure/site-sections.md) and groups, in published order. Click a section to edit it.

    The tree is read-only. Reorganize it in the [structure editor](../manage-your-site/site-structure/). Use the search, edit, and **+** icons on the **Content** header to find, rename, and add sections.

### Table of contents <a href="#the-table-of-contents" id="the-table-of-contents"></a>

<div data-with-frame="true"><figure><img src="../.gitbook/assets/25_12_10_gitbook_ui_2.png" alt=""><figcaption><p>The table of contents lists all the pages and links in your selected section.</p></figcaption></figure></div>

By default, the table of contents lists [pages, links, and page groups](../create-content/content-structure/page/#organizing-your-content) in your selected section. It sits to the right of the sidebar.

You can also manage [reusable content](../create-content/reusable-content.md) and [files](../create-content/blocks/insert-files.md) for the section.

From the **Pages** tab in the table of contents you can:

* Create new [pages](gitbook-ui.md#pages) and subpages.
* Create [page groups](gitbook-ui.md#groups).
* Add [external links](gitbook-ui.md#external-links).
* Access [the Action menu](gitbook-ui.md#the-actions-menu) <picture><source srcset="../.gitbook/assets/25_01_10_actions_icon_dark.svg" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/25_01_10_actions_icon_light.svg" alt=""></picture> for individual pages.

In the **Library** tab, you can:

* View and search reusable content, variables, images, and files in the section.
* View and insert reusable content from other sections.
* Create or import new Library items.
* Drag and drop Library items onto the page.
* Double-click a Library item to rename it.
* Preview images.
* Manage and download images and files.

Here’s a short video showing what you can do with the table of contents, particularly the Library tab:

{% embed url="https://youtu.be/gg-VZP2wl-I" %}

To focus on page content, hover next to the table of contents and click **Hide** <picture><source srcset="../.gitbook/assets/25_10_08_panel_left.svg" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/25_10_08_panel_left_1.svg" alt="The Hide button icon in GitBook"></picture>. To show it again, hover near the page edge and click **Show** <picture><source srcset="../.gitbook/assets/25_10_08_panel_right.svg" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/25_10_08_panel_right_1.svg" alt="The Show button icon in GitBook"></picture>.

### Section header <a href="#space-header" id="space-header"></a>

<div data-with-frame="true"><figure><img src="../.gitbook/assets/25_12_10_gitbook_ui_3.png" alt=""><figcaption><p>The section header sits at the top of the editor, and offers options that apply to the whole section.</p></figcaption></figure></div>

The section header contains information about the section you're currently viewing. It lets you view comments and history, configure [GitHub or GitLab Sync](../docs-as-code/git-sync/), and more.

{% hint style="info" %}
**The section header is adaptable**, and changes depending on the section and mode you're currently in.

For example, if you're editing a [change request](../collaborate/change-requests/), you see an overview of the change request, alongside options to open the editor, view changes, and merge your change request.

If you're viewing a read-only section, you need to open a new change request to edit the page, as live edits are locked.
{% endhint %}

<div data-with-frame="true"><figure><img src="../.gitbook/assets/25_12_10_gitbook_ui_4.png" alt=""><figcaption><p>The section header in a change request.</p></figcaption></figure></div>

The section header includes:

* **The section emoji or icon**\
  Choose an emoji or icon for your section to identify it in the sidebar.
* **The section name**\
  This name appears in the sidebar and on your published site.
* **The section's breadcrumbs**\
  The site — and group, if any — the section lives in.
* **Action menu**\
  Offers actions for your section. Similar to [page actions](gitbook-ui.md#the-actions-menu), available actions differ by editing mode.
* **Overview**\
  In a change request, view its title, description, participants, reviewers, changes, and comments.
* **Editor view**\
  Edit content with GitBook’s block-based editor.
* **Changes view**\
  This view [highlights changes](../collaborate/change-requests/#diff-mode) in a change request using diff view. Review changes before merging.
* **Preview**\
  Preview content before merging a change request.
* **Collaborators**\
  View avatars for people reading pages in the section. Click an avatar to open the page they are viewing.
* **Git Sync configuration**\
  Configure GitHub and GitLab [Sync](../docs-as-code/git-sync/) for the section.
* **The Share menu**\
  Publish and share your section, or invite others to collaborate.
* **Variables**\
  Create reusable [variables](../create-content/variables-and-expressions.md) for the section.
* **GitBook Agent**\
  Collaborate on section changes with [GitBook Agent](../gitbook-agent/overview.md).
* **Comments**\
  View [comments and discussions](../collaborate/comments.md) about section content.
* **Change requests**\
  Create, update, and delete [change requests](../collaborate/change-requests/).
* **Section history**\
  View [version history](../create-content/version-control.md) for the section or change request.
* **The Edit button**\
  If a section is published or [live edits](../collaborate/live-edits.md) are locked, **Edit** creates a [change request](../collaborate/change-requests/).

### Site tools <a href="#site-headers" id="site-headers"></a>

Site tools open from the top of the site sidebar in the main view. The site header keeps **Preview** and **Publish**.

* **Overview**\
  Essential site information, including its URL, publish status, audience, content, and top-level insights. Once your site is live, **Overview** links to it.
* **Change requests**\
  Change requests across your site's sections.
* **Site structure**\
  Use the [structure editor](../manage-your-site/site-structure/) to add, reorder, publish, and remove sections and groups. Search the structure editor to filter the site’s content.
* **Settings**\
  [Site settings](../manage-your-site/site-settings.md) include **General**, **Members**, **Agents**, **Audience**, **Domain and URL**, **Redirects**, and **Plan**.
* **Customize**\
  [Customize your site](../manage-your-site/customization/) with **Theme**, **Layout**, **AI Assistant**, and **Configure** options.
* **Extend**\
  **Connections**, **Channels**, **Docs Embed**, **MCP access**, and [**Integrations**](../manage-your-site/install-an-integration.md).

Under **Analyze**, the [site analytics](../analytics/insights/) reports show how people and agents read your site: **Traffic**, **Agents & MCP**, and **AI Assistant**.

Under **Improve**, GitBook checks your published docs and helps you fix what it finds:

* **Style guide**\
  Your site’s [style guide](../create-content/styleguide/) defines writing rules and conventions. GitBook Agent follows it when writing, editing, or reviewing content.
* **Content gaps**\
  [Content gaps](../analytics/content-gaps.md) lists the questions your docs don’t answer.
* **Broken links**\
  [Broken links](../analytics/broken-links.md) finds URLs that return a 404 and suggests redirects.

### Content editor

<div data-with-frame="true"><figure><img src="../.gitbook/assets/25_12_10_gitbook_ui_5.png" alt=""><figcaption><p>Write content and add blocks in the GitBook editor.</p></figcaption></figure></div>

The editor is the main part of your section. Write and insert content, then collaborate with your team in real time.

Insert [content blocks](../create-content/blocks/), write [Markdown](../create-content/formatting/markdown.md), [embed content](../create-content/blocks/embed-a-url.md), and collaborate with [GitBook Agent](../gitbook-agent/overview.md).

You can also comment on blocks and tag teammates.

### Page title and description <a href="#page-title" id="page-title"></a>

At the top of each page, set a title, add an optional emoji, and write a description. The title appears in the table of contents and forms the published URL slug.

Your page description can contain up to 200 characters. It appears as preview text in search engines.

{% hint style="info" %}
To change a page URL slug, open the page’s [Action menu](gitbook-ui.md#the-actions-menu) and click **Edit title & slug**.
{% endhint %}

### Page actions menu <a href="#the-actions-menu" id="the-actions-menu"></a>

The page’s **Action menu** <picture><source srcset="../.gitbook/assets/25_01_10_actions_icon_dark.svg" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/25_01_10_actions_icon_light.svg" alt="The Actions menu icon in GitBook"></picture> lets you duplicate, rename, or delete a page.

In the table of contents, hover over a page and click the <picture><source srcset="../.gitbook/assets/25_01_10_actions_icon_dark.svg" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/25_01_10_actions_icon_light.svg" alt="The Actions menu icon in GitBook"></picture> icon. You can also click the icon next to the page title.

{% hint style="info" %}
Available actions depend on whether you use [live editing](../collaborate/live-edits.md) or a [change request](../collaborate/change-requests/).
{% endhint %}

### Page options <a href="#page-options" id="page-options"></a>

<div data-with-frame="true"><figure><img src="../.gitbook/assets/25_12_10_gitbook_ui_6.png" alt=""><figcaption><p>The <strong>Page options</strong> side panel offers customization options for your documentation and navigation.</p></figcaption></figure></div>

Use page options to customize documentation layout and navigation. Page options are available only while editing.

Open **Page options** from the page’s **Action menu** <picture><source srcset="../.gitbook/assets/25_01_10_actions_icon_dark.svg" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/25_01_10_actions_icon_light.svg" alt="The Actions menu icon in GitBook"></picture> by selecting **Options**. You can also hover over the page title and click **Page options**.

{% hint style="info" %}
Some changes, such as disabling the table of contents, appear only on published documentation.
{% endhint %}

### Page outline

<div data-with-frame="true"><figure><img src="../.gitbook/assets/25_12_10_gitbook_ui_7.png" alt=""><figcaption><p>The page outline shows H1, H2, and H3 headings, allowing you to quickly jump to a specific section on an individual page.</p></figcaption></figure></div>

The page outline sits on the editor’s right side. It lets you jump to a page section.

The outline lists the H1, H2, and H3 [headings](../create-content/blocks/heading.md) on the page.

The page outline also appears on your published site. Toggle it in the [Page options](gitbook-ui.md#page-options) side panel.

{% hint style="info" %}
If the right-hand column isn't visible, your browser window might be under 1430 pixels wide. Use a window at least 1430 pixels wide to view and use the page outline.
{% endhint %}
