---
description: >-
  Customize icons, colors, themes and more granular settings across your
  published documentation
---

# Icons, colors, and themes

## Title, icon and logo

Find these settings in **Customize → General**, under **Identity**. Everything else on this page is in **Customize → Style**.

<figure><img src="https://1050631731-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FNkEGS7hzeqa35sMXQZ4X%2Fuploads%2FBYTJub4AuG2iJDCS31vp%2Ftitle_icon_logo%402x.png?alt=media&#x26;token=2e3fd867-a480-40da-919b-d5c1e6225317" alt="A GitBook screenshot showing title, icon and logo customization"><figcaption></figcaption></figure>

### Title

You can set any title you choose for your site. Note: this setting will only affect the title that displays _in the published documentation_. If you want to edit the title in the GitBook app, edit it at the top of the section.

### Description

Add a short description of what your site covers, up to 256 characters. Like the title, you can set it for each language.

GitBook uses the description as the meta description of pages that don’t have their own, and as the summary at the top of your site’s [llms.txt](../../getting-started/llm-ready-docs.md).

### Icon

You can set an emoji, or upload an icon of your own. The icon you set in **Customize → General** will be used as the favicon for your docs site. Changes can take a few minutes to appear on your published docs. If you don't see the new favicon, your browser may have cached the old one, so try a different browser.

{% hint style="info" %}
This setting will only affect the icon that displays _in the published documentation_. If you want to edit the icon used within the GitBook app, you can do so when editing content in the section itself.
{% endhint %}

### Custom logo <picture><source srcset="../../.gitbook/assets/Essential Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Essential Badge Light.png" alt=""></picture> <picture><source srcset="../../.gitbook/assets/Ultimate Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Ultimate Badge Light.png" alt=""></picture>

You can replace _both_ the published site’s title and icon with a custom logo so that your documentation better reflects your own branding. You can upload two versions: one for light mode and one for dark mode.

{% hint style="info" %}
**What’s the difference between the icon and logo options?**

The icon setting lets you upload a small, 132×132 px image, which will appear _alongside_ your site title and function as your site’s favicon. The custom logo option lets you upload a larger image (we recommend at least 600 px wide), which will completely replace any icon and title you’ve set.
{% endhint %}

## Themes

Themes let you customize the color scheme of your published content for both light and dark mode. There are four themes to choose from. The colors of your site will be directly impacted by the **primary color** and **tint** that you choose. These two selections affect various parts of the interface and can completely change the look and feel of your site.

<figure><img src="https://1050631731-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FNkEGS7hzeqa35sMXQZ4X%2Fuploads%2FtFNAAIZeXh1JKtnWepYZ%2Ftheme%402x.png?alt=media&#x26;token=d8d191df-5ed8-44b1-886a-bd9344add841" alt="A GitBook screenshot showing theme options"><figcaption></figcaption></figure>

### Clean

A modern theme featuring translucency and minimally styled elements. Your primary color (or tint) affects links and other highlighted interface elements.

_Clean is available for all sites and is the default theme._

### Muted

A sophisticated theme with decreased contrast between elements. The site background is more pronounced and blends in with the foreground, and some elements feature an inverted look, all based on your primary color (or tint).

_Muted is available for all sites._

### Bold <picture><source srcset="../../.gitbook/assets/Essential Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Essential Badge Light.png" alt=""></picture> <picture><source srcset="../../.gitbook/assets/Ultimate Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Ultimate Badge Light.png" alt=""></picture>

A high‑impact theme with prominent colors and strong contrasts. Your primary color (or tint) will be used for the header of the site, and other highlighted elements like icons are colored along with it.

_Bold is only available for Essential or Ultimate sites._

### Gradient <picture><source srcset="../../.gitbook/assets/Essential Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Essential Badge Light.png" alt=""></picture> <picture><source srcset="../../.gitbook/assets/Ultimate Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Ultimate Badge Light.png" alt=""></picture>

A trendsetting theme featuring a gradient background and splashes of color. The gradient and highlighted elements will be colored by your primary color (or tint).

_Gradient is only available for Essential or Ultimate sites._

## Colors

<figure><img src="https://1050631731-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FNkEGS7hzeqa35sMXQZ4X%2Fuploads%2FkfBttkCRhIqoNFZGXkX4%2Fcolors%402x.png?alt=media&#x26;token=2ddbf1b0-7893-4fc2-a849-f92656b3151f" alt="A GitBook screenshot showing color customization"><figcaption></figcaption></figure>

Each color has a value for light mode and one for dark mode, shown side by side in one control: the light half on the left, the dark half on the right. Click a half to pick its color, and the preview switches to that mode.

### Primary color

Your site’s primary color will affect the styling of highlighted interface items and navigational elements like links, the current page and section, breadcrumbs, and primary header buttons.

GitBook automatically adjusts colors on individual elements for readability if the contrast with the background is too low or when a visitor’s system requests higher contrast.

### Tint color

Your site’s tint color will subtly change the color of all text and icons across your entire site, including header links, icon color, and UI elements like the **Ask or search** bar.

The tint color will _not_ affect navigational elements like links and buttons, which always use the primary color.

In the **Tint** menu you’ll see suggested colors based on your primary color selection. You can select one to preview it, choose your primary color as your tint, or pick a completely custom color with the color picker.

<details>

<summary>Using tint to set your background color</summary>

If you pick a tint that’s very light (close to white) or very dark (close to black), and that color is close to a neutral shade, GitBook uses it as the exact background color of your site instead of the default white or dark background. This lets you give your docs a subtle off-white or warm-paper feel in light mode, or a specific deep-dark backdrop in dark mode, just by choosing the right tint.

{% hint style="info" %}
A couple of things to keep in mind:

* The tint needs to be close to neutral (only lightly colored). A strongly colored tint keeps GitBook’s standard background and only tints the accents.
* It needs to be clearly light or clearly dark. A mid-tone gray won’t change the background.
* With the **Bold** theme, the tint styles the header rather than the page background, so the background stays as it is.
{% endhint %}

</details>

### Semantic colors <picture><source srcset="../../.gitbook/assets/Essential Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Essential Badge Light.png" alt=""></picture> <picture><source srcset="../../.gitbook/assets/Ultimate Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Ultimate Badge Light.png" alt=""></picture>

Semantic colors are applied to hint blocks within your published content, and can also be applied to code blocks. Find them under **More colors**, below the main colors.

You can change the background color of each hint style; these changes will be reflected on the published site you’re customizing.

{% hint style="info" %}
**Note:** Hint blocks in the GitBook editor will always remain in their standard colors and will not match your site’s semantic colors.
{% endhint %}

### Code theme <picture><source srcset="../../.gitbook/assets/Essential Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Essential Badge Light.png" alt=""></picture> <picture><source srcset="../../.gitbook/assets/Ultimate Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Ultimate Badge Light.png" alt=""></picture>

Code themes change the appearance of code and API blocks in your published documentation. Find them under **Code blocks**.

The themes list includes:

* **Adaptive themes** – These standard light and dark mode themes use your site’s color palette to match your brand.
* [**Shiki**](https://shiki.style/themes) **themes** – Choose from more than 60 theme presets in both light and dark modes.

You can choose individual code themes for your docs’ light and dark mode. And you can use any light or dark color scheme in any mode, such as a dark code theme when your docs are in light mode.

By default, your chosen theme will apply to both code blocks and OpenAPI blocks. If you want to set a different theme for OpenAPI blocks, click the **Customize per block type** <picture><source srcset="https://1050631731-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FNkEGS7hzeqa35sMXQZ4X%2Fuploads%2F6uYUpJto7WTkJf9BUPHv%2Fsettings%20-%20dark.svg?alt=media&#x26;token=bf52415f-e999-43a2-9a1a-c85176a014cd" media="(prefers-color-scheme: dark)"><img src="https://1050631731-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FNkEGS7hzeqa35sMXQZ4X%2Fuploads%2FwkBqgOPry9HAcW4cxJk0%2Fsettings.svg?alt=media&#x26;token=67bdbb00-ebf3-4a2d-9df8-0c822406f71c" alt=""></picture> button.

## Modes

Find these settings under **Light & dark**.

### Show mode toggle

Enable this if you want visitors to manually toggle between light and dark mode. Readers can find the toggle at the bottom of any published page, on both desktop and mobile.

### Default mode

Choose whether visitors see your content in light or dark mode by default. If **Show mode toggle** is enabled, they can switch modes; if disabled, they’ll only see the mode you choose here.

_Note: to change the theme within the GitBook app, go to your Settings menu at the bottom of the sidebar._

## Site styles

<figure><img src="https://1050631731-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FNkEGS7hzeqa35sMXQZ4X%2Fuploads%2FB8hReiw1xjsXedx7kM2J%2FSite%20styles%402x.png?alt=media&#x26;token=99b1f18b-d1f3-42e4-b11f-4b7bee1c4ceb" alt="A GitBook screenshot showing site style settings"><figcaption></figcaption></figure>

Fonts are under **Fonts**, and icons, corners, depth, and links are under **Details**.

### Font family <picture><source srcset="../../.gitbook/assets/Essential Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Essential Badge Light.png" alt=""></picture> <picture><source srcset="../../.gitbook/assets/Ultimate Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Ultimate Badge Light.png" alt=""></picture>

Choose a standard and monospace font family for your published content from a curated list of popular options.

#### Main font

This is the font that will, by default, be used across your entire site. It will always be used for body copy and UI copy on your site.

#### Headings

The headings font is optional and will only apply to Page, H1, H2, and H3 headings on your site. By default the heading font is set to match the main font on your site.

#### Monospace

Monospace fonts are used in code blocks and OpenAPI blocks on your docs site.

### Custom fonts <picture><source srcset="../../.gitbook/assets/Ultimate Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Ultimate Badge Light.png" alt=""></picture>

Upload your own standard and monospace fonts to align your published content with your brand’s style guide. To upload a font, click **Add custom font** and follow the instructions. You must upload a font file for both regular and bold weights.

GitBook currently supports `.woff` and `.woff2`. For other formats, please contact [support@gitbook.com](mailto:support@gitbook.com).

### Icons <picture><source srcset="../../.gitbook/assets/Essential Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Essential Badge Light.png" alt=""></picture> <picture><source srcset="../../.gitbook/assets/Ultimate Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Ultimate Badge Light.png" alt=""></picture>

When using page icons, set the weight and style of the displayed icons here.

This setting controls the weight and style of page icons on your published site. It doesn't define page-group icons or inline icons. Set page-group icons in the section table of contents. Add inline icons in [inline.md](../../create-content/formatting/inline.md "mention").

### Corner style

Choose either rounded or straight corners to match your brand’s style preferences.

### Depth style

Choose between two depth styles, which apply to cards, buttons and any other element with a shadow:

* **Subtle:** Some shadows and elevation.
* **Flat:** No shadows or elevation.

### Link style

Choose between two link designs:

* **Default:** highlights the entire link in your primary or tint color.
* **Accent:** adds a colored underline to the link, leaving the text color unchanged.

## Sidebar styles

<figure><img src="https://1050631731-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FNkEGS7hzeqa35sMXQZ4X%2Fuploads%2FjAXB2lbCWFVFhHTDmY3s%2Fsidebar_styles%402x.png?alt=media&#x26;token=c922b2e7-04de-4140-97e0-802375f9c92f" alt="A GitBook screenshot showing sidebar style options"><figcaption><p>This menu gives you a visual idea of how the different styles will change the look of your sidebar.</p></figcaption></figure>

Find these settings under **Sidebar**.

### Background style

Choose the background style for the sidebar container. The color is derived from your selected theme.

There are two options, **Default** and **Filled**. Each shows a preview of how it changes your table of contents.

### List style

Choose the style for the sidebar list and its selected items. There are three options, **Default**, **Pill**, and **Line**. Each shows a preview of how it changes your table of contents.
