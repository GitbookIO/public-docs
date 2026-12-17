---
description: >-
  Publish documentation for multiple product versions or languages in a single
  site
---

# Content variants

You can publish multiple versions of the same documentation as part of a single docs site. These variants will be available to the end users via the variant picker at the top of the table of contents on the published site.

<figure><img src="../../.gitbook/assets/25_12_10_adding_a_section@2x.png" alt="A GitBook screenshot showing a docs site&#x27;s structure"><figcaption></figcaption></figure>

### Add multiple languages or versions

A site with multiple variants is useful if you need to keep variations of your content together — such as if you’re documenting multiple versions of an API (v1, v2, v3, etc.), or documenting your content in different languages.

{% hint style="info" %}
Variants can contain any content, but it’s recommended to use them as _variations of the same content_. If your content is semantically different, consider adding it as [sections](site-sections.md) instead.
{% endhint %}

When adding a translation or multiple languages as a variant, it’s best practice to set the language of your variant to give your users the best experience when navigating your docs.

Adding multiple variants with languages set will move the language picker to the upper right, giving a cleaner, more direct experience than the default variant picker.

Search on your published site keeps to the variant a reader is viewing. For example, a reader on v2 who searches another section gets results from that section’s v2. If that section has no matching variant, search covers all of its variants.

### Adding a variant to your docs site

Open **Site structure**. The structure tree shows all the content of your site.

To add a variant, select the section you'd like to add to and click **Add variant**, then choose the content to add. The new variant is then added to the list of variants within the chosen section and will be available to visitors in the variant dropdown on your site.

### Changing a variant

To change a variant's title or slug, select it in the structure tree, edit the field(s) you'd like to change, then click **Save**. To remove the variant, click **Remove**.

If your site supports multiple languages, you can also translate variant titles so the picker shows localized labels. See [Multilingual sections](multilingual-sections.md).

{% hint style="info" %}
Changing a variant's slug will change its canonical URL. GitBook will create an automatic redirect from the old URL to the new one. You can also [manually create redirects](../../publish/site-redirects.md).
{% endhint %}

To replace a variant’s content, select the variant and click **Remove**. Then select the section and click **Add variant** to add the new content.

### Reordering variants

Your site displays variants in the order that they appear in the structure tree. Variants can be reordered by grabbing the **Drag handle** <picture><source srcset="../../.gitbook/assets/25_01_10_options_dark.svg" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/25_01_10_options_light.svg" alt="The Options menu icon in GitBook"></picture> and moving it up or down. The changed order will be reflected on your site immediately.

You can also use the keyboard to select and move content: select a section or variant with the space bar, then use the arrow keys to move it up or down. Hit the space bar again to confirm the new position.

### Moving a variant to another section

To move a variant, drag it onto another section in the structure tree, or between that section’s variants. The variant keeps its path unless the new section already uses that path, and it takes the conditions of its new section. Moving it into a hidden section hides it.

You can’t move a section’s only variant, or its last visible one. If the variant was its section’s default, the first remaining variant becomes the default.

### Setting a default variant

If you have multiple variants within a section, one variant will be marked as the default. This variant is shown when visitors arrive on your site (or when they visit a section). Other variants each have a slug that is appended to the site's URL.

To set a variant as default, click on the **Actions menu** <picture><source srcset="../../.gitbook/assets/25_01_10_actions_icon_dark.svg" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/25_01_10_actions_icon_light.svg" alt="The Actions menu icon in GitBook"></picture> in the variant’s table row and then click **Set as default**.

{% hint style="info" %}
Setting a variant as default removes its slug field, as it will be served from the section root instead. GitBook will redirect the variant's slug to the appropriate path, to ensure visitors keep seeing your content.
{% endhint %}

### Remove a variant from a site

To remove a variant from a site, open **Site structure**, select the variant, and click **Remove**. You can also open the variant’s row menu and choose **Remove**.

{% hint style="success" %}
Removing a variant from your site will remove it from the published site, but **will not delete the content itself** — you can still find it in [All content](../../create-content/content-structure/all-content.md).
{% endhint %}
