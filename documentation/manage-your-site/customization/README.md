---
description: Create branded documentation with a custom logo, fonts, colors, links and more
---

# Site customization

You can customize how your published documentation looks, how visitors navigate it, and the features on its pages.

You can apply customizations to your entire docs site as a site-wide theme, or to individual variants and site sections.

<figure><img src="../../.gitbook/assets/25_07_16_customization_demo.png" alt="A GitBook screenshot showing a customized docs site"><figcaption><p>You can create all kinds of site designs using GitBook’s built-in customization options.</p></figcaption></figure>

### Customize pages

Open **Customize** in the site sidebar. Its settings are split into six pages:

* **General** – Your site’s [title, description, icon, and logo](icons-colors-and-themes.md#title-icon-and-logo), where the logo links to, and its [privacy policy](extra-configuration.md#privacy-policy).
* **Style** – The [theme, colors, light and dark mode, fonts, details, code blocks, and sidebar](icons-colors-and-themes.md) of your site.
* **Navigation** – The [header, search, announcement banner, and footer](layout-and-structure.md).
* **Page features** – [Page actions, page ratings, pagination, and external links](extra-configuration.md).
* **Social** – The [image shown when your pages are shared, and your social accounts](sharing-and-social.md). Its preview shows how a link to a page looks when it’s shared.
* **AI Assistant** – [AI Assistant](../../ai-for-your-readers/gitbook-ai-assistant.md) settings, which always apply to the whole site.

Each page shows its settings in a panel next to a live preview of your site. Use the toolbar above the preview to show drafts, switch between light and dark mode, and switch between desktop and mobile. The address above the preview shows your site’s URL and audience. Click it to copy the URL, change the audience, or visit the site. Click **Save** at the bottom of the panel to apply your changes, or **Discard** to undo them.

### Customizing sites with multiple sections or variants

If you have a docs site with multiple sections or variants, you can control the customization of each one individually.

Select the whole site or a specific section or variant with the picker at the top of the settings panel, next to the page title.

* **Site-wide settings** – These automatically apply to all sections.
* **Section- or variant-specific settings** – If you’re using site sections or variants, you can set specific customization that will override the default site-wide setting.

<figure><img src="../../.gitbook/assets/25_12_10_customization@2x.png" alt="A GitBook screenshot showing the customization panel"><figcaption><p>The customization panel in GitBook.</p></figcaption></figure>

{% hint style="warning" %}
Changes you make to specific site sections will override the site-wide customization settings, even if you change the site-wide setting again later.

You can reset customization overrides back to the site-wide default by clicking the **Reset** button <picture><source srcset="../../.gitbook/assets/25_02_19_reset_icon_dark.svg" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/25_02_19_reset_icon_light.svg" alt="The Reset icon in GitBook"></picture> next to the picker.
{% endhint %}

### What counts as ‘Advanced customization’?

Every GitBook user can take advantage of basic customization options on their docs site. Essential or Ultimate site plan users can also use advanced customization features to further tweak their docs to match their brand.

Advanced customization options include:

* **Custom logo** – Add a logo that replaces the emoji and title at the top of your docs site.
* **Icon style** – Change the weight and style of page icons in your docs site.
* **Custom fonts** – Change the primary font and monospace font of your docs site.
* **Footer** – Add a custom logo, copyright text and navigation to a footer at the bottom of your documentation.
* **Bold and Gradient themes** – Change the background color for your header, or add a gradient background to your entire site with these new themes.
* **Semantic colors** – Change the background color of hint blocks and the styling of code blocks within your published content.
* **Code themes** – Change the appearance of code and API blocks in your published documentation using either preset themes or adaptive themes that use your site's colors.

### What cannot be customized?

The options above provide lots of ways for you to customize your site, but there are a few things that you won’t be able to customize, regardless of [your chosen plan](../../account-and-billing/plans/).

1. It’s not possible to customize the layout of the elements on the page (However, it _is_ possible to [hide certain elements on specific pages](../../create-content/content-structure/page/)).
2. It’s not possible to insert custom code (such as CSS, HTML or JS) directly into your GitBook site. We already integrate with a number of popular tools, and offer [rich embeds](../../create-content/blocks/embed-a-url.md) for many more.
3. It’s not possible to remove the small “Powered by GitBook” link that appears in published documentation.
