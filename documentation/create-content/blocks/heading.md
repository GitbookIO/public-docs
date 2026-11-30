---
description: Add heading blocks to a page to organize your content and improve SEO
---

# Headings

Headings help give your documents structure — and using keywords in headings will also help search engines understand that structure, which can help your page rank higher in search results.

GitBook offers four levels of headings. Heading levels 1 (H1), 2 (H2), and 3 (H3) appear in the [page outline](../../reference/gitbook-ui.md#page-outline). Heading 4 (H4) doesn't, so use it for smaller sections you still want to link to, such as the title of a step.

### Anchor links

When you add a heading to a page, it creates an anchor link. You can then link directly to these specific sections, to point people to relevant information.

#### Link to an anchor

You can see anchor links in public content, or private content in read-only mode, by hovering over the heading and clicking the `#` link icon that appears to its left. This will update the URL in your browser’s top bar, so you can copy it to use elsewhere.

If the `#` icon doesn't appear on a published page, check that **Show anchor links** is turned on in the page's [layout options](../content-structure/page/#layout).

If you want to link to a particular anchor from a page within your section, you can use a [relative link](../formatting/inline.md#relative-links), which will update if you change the heading to prevent the link from breaking.

#### Edit an anchor

By default, the anchor link will be identical to the text in your heading. If you plan to link to that URL outside of GitBook, changing the heading in the future will break the anchor link. The link will then take visitors to the top of the page, rather than the anchor location.

To avoid this, you can manually set the anchor link by opening the **Options menu** <picture><source srcset="../../.gitbook/assets/25_01_10_options_dark.svg" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/25_01_10_options_light.svg" alt="The Options menu icon in GitBook"></picture> for the heading, then choosing **Edit anchor**. You can then enter the anchor link you wish to use — this will remain the anchor even if you change the heading itself.

#### Protected anchor terms

GitBook adjusts generated anchors containing terms commonly blocked by ad blockers. This prevents ad blockers from hiding the heading or breaking its link.

For example, a heading containing “Advertise” can generate `#never-a-dvertise`. A heading containing “Advertising” can generate `#a-dvertising`.

Use the generated URL when linking to the heading. You can also set a custom anchor in **Edit anchor**.

### Representation in Markdown

GitBook generates SEO-optimized pages, meaning page titles in GitBook are automatically represented in markdown as a first-level heading:

```markdown
# I'm a page title
```

This means that if you [sync your content with Git](../../docs-as-code/git-sync/), headings added through the editor will be represented as one level lower:

{% code overflow="wrap" %}
```markdown
## My heading 1
### My heading 2
#### My heading 3
##### My heading 4
```
{% endcode %}

### Heading examples <a href="#example-of-a-heading" id="example-of-a-heading"></a>

## My heading 1

### My heading 2

#### My heading 3

##### My heading 4

{% hint style="info" %}
Page titles are separate from heading blocks in the page body. If you hide the page title in **Page options**, your H1, H2, H3, and H4 headings still appear.
{% endhint %}
