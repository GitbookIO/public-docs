---
description: Customize and edit settings across your published site
---

# Site settings

<figure><img src="../.gitbook/assets/26_03_30_site_settings@2x.png" alt="A GitBook screenshot showing site settings"><figcaption><p>Update the settings for your published documentation.</p></figcaption></figure>

### General

<details>

<summary>Site name</summary>

Change the name of your site. If you don't have a custom logo, this is the name that your site visitors will see.

</details>

<details>

<summary>Insights cookie</summary>

If you want to use GitBook’s [site analytics](../analytics/insights/), your site will use cookies to identify returning visitors and gather the data needed to view your analytics. You can choose to disable these cookies, but it will prevent you from using site analytics.\
\
The cookies notice appears when your site has analytics enabled through an integration, especially **Google Analytics**.

To remove the notice, open **Extend → Integrations**. Then disable or remove **Google Analytics**.

Disabling these cookies also turns off [site analytics](../analytics/insights/) for that site.

</details>

<details>

<summary>Published change request previews</summary>

Under **Published previews**, choose whether visitors can preview change requests and historical revisions on your site’s published URLs. New sites have this turned off by default. Signed-in GitBook members can still preview changes. When it’s off, links to a published change request or revision redirect to the site preview.

</details>

<details>

<summary>Unpublish site</summary>

Unpublish your site, but keep its settings and customizations. You can publish your site again at any time.

</details>

<details>

<summary>Delete site</summary>

Unpublish and remove your site from the **Docs site** section in the GitBook app.

**Note:** Deleting a site is a permanent action and cannot be undone. Any settings and customizations will be lost, but your content will remain in its [space](../create-content/content-structure/space.md).

</details>

<details>

<summary>Members</summary>

Manage who can access and administer your docs site.

Open **Settings → Members** to invite members or teams and see who has access. You can also use **Manage members** from the site’s **Overview** page.

Site permissions are available on all plans.

By default, new sites derive permissions from their linked [spaces](../create-content/content-structure/space.md), until you update permissions from the site permissions modal.

Site permissions can also affect the permissions of linked spaces that use **Inherited** mode. For these spaces, site permissions take precedence over the role a member gets from the organization or a parent collection. Access given directly to a member or team on the space still takes precedence over the site. See [Permissions and inheritance](../collaborate/member-management/permissions-and-inheritance.md) for the full order.

</details>

### Agents

{% content-ref url="../gitbook-agent/overview.md" %}
[overview.md](../gitbook-agent/overview.md)
{% endcontent-ref %}

### Styleguide

Create, reuse, or detach the style guide that defines your team's writing rules and keeps GitBook Agent consistent.

{% content-ref url="../create-content/styleguide/" %}
[styleguide](../create-content/styleguide/)
{% endcontent-ref %}

### Audience

<details>

<summary>Audience</summary>

Choose who sees your published content. See [publish-a-docs-site](../publish/publish-a-docs-site/ "mention") for more info.

</details>

<details>

<summary>Adaptive content <picture><source srcset="../.gitbook/assets/Ultimate Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/Ultimate Badge Light.png" alt=""></picture></summary>

Turn on adaptive content for your site pages, variants, and sections. [Adaptive content](../publish/adaptive-content/) lets you hide or show content for different visitors, depending on their permissions.

Your visitor token signing key will also be displayed here.

</details>

### Domain and URL

<details>

<summary>Custom domain</summary>

Configure a custom domain to unify your site with your own branding. See [custom-domain](../publish/custom-domain/ "mention") for more info.

</details>

<details>

<summary>GitBook Subdirectory</summary>

Publish your content on a subdirectory (e.g. `yourcompany.com/docs`). Learn more in [setting-a-custom-subdirectory](../publish/custom-domain/setting-a-custom-subdirectory/ "mention").

</details>

### Redirects

{% content-ref url="../publish/site-redirects.md" %}
[site-redirects.md](../publish/site-redirects.md)
{% endcontent-ref %}

### Features

<details>

<summary>PDF export <picture><source srcset="../.gitbook/assets/Essential Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/Essential Badge Light.png" alt=""></picture> <picture><source srcset="../.gitbook/assets/Ultimate Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/Ultimate Badge Light.png" alt=""></picture></summary>

Let your visitors export your site as a PDF. See [pdf-export.md](../publish/pdf-export.md "mention") for more info.

</details>

<details>

<summary>Page ratings <picture><source srcset="../.gitbook/assets/Essential Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/Essential Badge Light.png" alt=""></picture> <picture><source srcset="../.gitbook/assets/Ultimate Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/Ultimate Badge Light.png" alt=""></picture></summary>

Choose whether or not visitors to your published content can leave a rating on each page to let you know how they feel about it. They’ll be able to choose a sad, neutral, or happy face.

You can review the results of these ratings by opening [**Analyze → Traffic**](../analytics/insights/traffic.md) in your site’s sidebar, then selecting **Page feedback**.

</details>

### Plan

{% content-ref url="../account-and-billing/plans/" %}
[plans](../account-and-billing/plans/)
{% endcontent-ref %}

### Elsewhere in the site sidebar

These site options are outside **Settings**:

* **Customize → AI Assistant**: turn AI Assistant on or off, and choose where it appears and how it greets visitors. The search box placement (AI Assistant Ask) is available on Essential and Ultimate site plans. The sidebar placement (AI Assistant Chat) is available on Ultimate. AI features use AI credits. See [gitbook-ai-assistant.md](../ai-for-your-readers/gitbook-ai-assistant.md "mention").
* **Extend → MCP access**: configure MCP servers that AI Assistant can use when answering questions inside your docs. Available on Ultimate site plans. See [mcp-servers-for-published-docs.md](../ai-for-your-readers/mcp-servers-for-published-docs.md "mention").
* **Extend → Connections**: bring external content into your site. See [connections.md](../ai-for-your-readers/connections.md "mention").
* **Extend → Docs Embed**: copy the embed script URL. See [embedding](../publish/embedding/ "mention").
* **Site structure**: add, reorder, and remove sections and variants. See [site-structure](site-structure/ "mention").
