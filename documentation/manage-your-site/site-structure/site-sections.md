---
description: Organize separate products, audiences, or topics in one published site.
---

# Sections

{% hint style="info" %}
This feature is available on Premium and Ultimate site plans.
{% endhint %}

<figure><img src="../../.gitbook/assets/25_12_10_site_sections@2x.png" alt="A GitBook screenshot showing sections on a docs site"><figcaption><p>Example of a GitBook site with sections</p></figcaption></figure>

Sections let you centralize your documentation in one site. Use them to organize separate products. You can also serve different audiences with tailored content.

Group sections to create a dropdown in your navigation bar. Groups add hierarchy to your site.

### Sections or variants?

Each section holds its own content. Use sections for distinct documentation areas. These can represent products, audiences, or topics.

For variations of the same content, use [content variants](variants.md). Variations include localizations and historical product versions.

### Add a section

To add a section:

1. In the site sidebar, open **Site structure**.
2. Click **New**, then select **Section**.
3. In the **Add section** dialog, create new content from **Blank** or a template, or choose **Use existing content**.

The section appears in the structure tree. It also appears as a tab on your published site.

<figure><img src="../../.gitbook/assets/25_12_10_structure_tree@2x.png" alt="A GitBook screenshot showing site section structure"><figcaption><p>Add structure to your docs with sections.</p></figcaption></figure>

### Create a section group

Section groups create a navigation dropdown under one heading. Grouped sections can have an optional description. The description appears below the section title.

To create a group:

1. Click **New**, then select **Group**.
2. Enter a title and choose an icon.
3. Click **Add**.

Groups start as drafts and aren’t visible on your published site until you undraft them.

To show a section group only to some visitors, open the group’s actions menu and set **Site audience** to **Conditional**. See [Conditional section groups](../../publish/adaptive-content/adapting-your-content.md#conditional-section-groups).

If your site supports multiple languages, translate group titles, section titles, and descriptions. See [Multilingual sections](multilingual-sections.md).

### Edit a section

To edit a section:

1. Select the section in the structure tree.
2. Change the title, icon, description, or slug.
3. Click **Save**.

To delete a section, click **Remove**.

{% hint style="info" %}
Changing a section’s slug changes its canonical URL. GitBook creates a redirect from the old URL. You can also [create redirects manually](../../publish/site-redirects.md).
{% endhint %}

### Hide a section

**Show in site navigation** controls whether a section appears in your site’s top navigation. Hiding a section removes it from published navigation. It doesn’t delete the section or its content.

To hide a section:

1. In the site sidebar, open **Site structure**.
2. Open the section’s row menu.
3. Turn off **Show in site navigation**.

This setting controls section visibility. It differs from **Hide page**, which hides a page from a section’s table of contents. Visitors won’t see hidden sections in published site navigation.

### Reorder sections

Sections appear in the same order as the structure tree. To reorder a section, drag its drag handle up or down. The section’s content moves with it. The new order appears on your site immediately.

To use a keyboard:

1. Press **Space** to select a section.
2. Press an arrow key to move the section.
3. Press **Space** to confirm.

### Set the home section

The home section appears when visitors open your site. It loads at your site’s root URL. Other sections add a slug to the root URL.

To set the home section:

1. Select the section in the structure tree.
2. Click **Set as home**.

### Set the home variant

If a section has multiple variants, choose which variant visitors open first.

To set the home variant:

1. Open **Site structure**.
2. Expand the section to update.
3. Select the variant visitors open first.
4. Click **Set as home**.

### Remove a section

To remove a section:

1. In the site sidebar, open **Site structure**.
2. Select the section.
3. Click **Remove**.

{% hint style="success" %}
Removing a section unpublishes it and its variants. It doesn’t delete the content. You can still find it in [All content](../../create-content/content-structure/all-content.md).
{% endhint %}
