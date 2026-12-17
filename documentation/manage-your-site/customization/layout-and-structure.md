---
description: Customize the layout and structure of your published documentation
---

# Layout and structure

Find these settings in **Customize → Navigation**. Pagination is on **Customize → Page features**.

### Header

<figure><img src="../../.gitbook/assets/25_12_10_header@2x.png" alt="A GitBook screenshot showing header customization settings"><figcaption></figcaption></figure>

**Search bar**

Change the position and look of the search bar between prominent (centered in the header) and subtle (located in the upper right corner). Turning off the header entirely will place the search bar in the sidebar instead.

**Full-screen search**

Turn on **Full-screen search** to open search over the whole page instead of in a popover. Each result shows its title, a few lines of matching text, and its path, and readers can filter results by section, version, and language. Pressing **Back** in the browser closes the search and returns readers to the page they were on.

Full-screen search is off by default and applies to your whole site. If you turn off the header, the setting moves to its own **Search** panel on the same page.

**Navigation**

Add header links to your site. You could use header links to point to important parts of your documentation, or link back to your main website.

You can choose what appearance you would like your link to have—normal link, primary button, or secondary button. When enabled, simply add a title and a URL for each link. We support two levels of header navigation, meaning you can have sub‑links that appear in a dropdown menu.

If your site uses authenticated access or adaptive content, you can add sign-in and sign-out links or buttons. Use GitBook's [built-in login and logout URLs](../../publish/site-audience/authenticated-access/#built-in-login-and-logout-urls) as the link URL. Enter the full URL, including your site's domain. For example, `https://docs.example.com/~gitbook/auth/login` or `https://docs.example.com/~gitbook/auth/logout`.

Use `localizedTitle` to localize header link and button titles, alongside site, section, and section group titles.

### Announcement <picture><source srcset="../../.gitbook/assets/Essential Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Essential Badge Light.png" alt=""></picture> <picture><source srcset="../../.gitbook/assets/Ultimate Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Ultimate Badge Light.png" alt=""></picture>

Toggle this option on to add an announcement banner to the top of your published site. You can add a message and optionally include a link and call to action, which will appear after your message in the banner.

You can also change the announcement style using the same options as hint blocks—Info, Warning, Danger, and Success. The color of these styles is determined by your semantic colors settings.

### Pagination

Control the display of the “previous” and “next” buttons that appear at the bottom of each page in your section. You can also set this feature for specific pages. Find it in **Customize → Page features**.

### Footer <picture><source srcset="../../.gitbook/assets/Essential Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Essential Badge Light.png" alt=""></picture> <picture><source srcset="../../.gitbook/assets/Ultimate Badge Dark.png" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/Ultimate Badge Light.png" alt=""></picture>

<figure><img src="../../.gitbook/assets/25_12_10_footer@2x.png" alt="A GitBook screenshot showing footer customization settings"><figcaption></figcaption></figure>

**Logo**

Add your logo or another image in the footer.

**Copyright text**

Add copyright information to your footer.

**Navigation**

Add links in your footer, organized into multiple sections. Similar to the header, add a title and URL for each link, and include a section title for each group of links.

Use `localizedTitle` to localize footer link and group titles, alongside site, section, and section group titles.
