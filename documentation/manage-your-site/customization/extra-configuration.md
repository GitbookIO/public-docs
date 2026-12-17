---
description: Configure extra options for your published documentation
---

# Extra configuration

Open **Customize → Page features** to choose what visitors can do on each page: page actions that help them add your content to AI tools like ChatGPT, page ratings, [pagination](layout-and-structure.md#pagination), and how external links open. The logo link and the privacy policy are on **Customize → General**.

On this page you’ll learn what each of these options does and how to enable or disable them.

### Localize user interface

The user interface of your published content uses the language of each variant. This applies translations to the non-custom areas of the interface.

To change it, set the variant’s language in **Site structure**, or open the space and choose **Language** from its actions menu. See [Content variants](../site-structure/variants.md).

The language will _not_ auto-translate your actual content, but it can help match the interface to the language you’re writing in. To learn more about translating your content, head to the [Translations](../../gitbook-agent/translations.md) section.

Is there a language we don’t yet offer that you’d like to see included? [Let us know](https://github.com/GitbookIO/gitbook/issues), or [contribute your own translation](https://www.gitbook.com/solutions/open-source)!

### Logo link

In **Customize → General**, under **Logo link**, you can set a custom URL for the logo in the top-left corner of your docs site.

By default, clicking the logo or site title will lead users back to the first page of your docs site. You can set a custom URL outside your site — or a page, section or variant on your site — to be opened instead. If your docs are part of a larger website this can help visitors navigate back to your own landing page.

### External links

The **External links** section in **Customize → Page features** controls the behavior when your site users click a link to an external URL. By default, these links will open in the same tab, but you can switch this to open in a new tab if that’s your preference. Authors can still choose the same tab or a new tab for a single link in the editor.

### Page actions

Page actions adds a page-level dropdown to every page of your docs, allowing users to perform quick actions on a page's content — ideal for using your docs content as context within an AI prompt.

You can disable this option in **Customize → Page features** if you do not wish to show page actions in your published docs.

If you disable **Page actions**, GitBook also disables the MCP server at `~gitbook/mcp`. To use MCP, keep **Page actions** turned on and **Connect with MCP server** in **Enabled actions**.

<figure><img src="../../.gitbook/assets/25_12_10_configure@2x.png" alt=""><figcaption></figcaption></figure>

#### Control page actions with adaptive content

If adaptive content is enabled, every enabled page action except **Open assistant** has a **Site audience** option:

* **Default** shows the action to every visitor.
* **Conditional** shows it only when a visitor matches an adaptive content condition.

For example, show **Edit on GitHub/GitLab** only to internal visitors:

```javascript
visitor.claims.isInternal === true
```

GitBook shows a condition icon beside actions with a condition. Select a visitor segment in the customization preview to check which actions that segment sees.

#### Open in AI providers

Enable this option to display an action to open ChatGPT or Claude with the page content.

#### Copy/View as Markdown

Enable this option to display an action to copy or view the page as Markdown.

#### Connect with MCP server

Add this action to **Enabled actions** to turn on your site’s MCP server and display its link in the page actions menu.

The MCP server works only while this action is in **Enabled actions**. If you move it to **Available actions**, `~gitbook/mcp` returns `404`. To learn more, see [MCP servers for published docs](../../ai-for-your-readers/mcp-servers-for-published-docs.md).

#### Edit on GitHub/GitLab

If your section is connected to a Git repository, you can enable this option in **Customize → Page features** to show a link for your users to contribute to your documentation from your linked repository.

#### Export PDF

Enable this option to allow visitors to [export a PDF](../../publish/pdf-export.md) of your documentation.

### Page ratings

Turn on **Page ratings** to let visitors rate each page with a sad, neutral, or happy face. Review the results in **Analyze → Engagement** under **Page feedback**. Page ratings are available on Essential and Ultimate site plans.

### Social preview

Choose how your pages appear when they’re shared on social media in **Customize → Social**: pick a style for the image GitBook generates for each page, or upload your own. See [Sharing and social](sharing-and-social.md#social-preview).

### Privacy policy

In **Customize → General**, under **Privacy**, you can link to your own privacy policy to help visitors understand how your GitBook content uses cookies and how you protect their privacy. If you choose not to set one, your site will default to [GitBook’s privacy policy](https://gitbook.com/docs/policies/privacy-and-security/statement/cookies).
