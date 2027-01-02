---
description: "Add one or more updates to a page —\_perfect for adding a changelog to your site"
---

# Updates

An updates block lets you add a changelog to any page. Each update has a date, optional tags, and supports any block content inside it — text, images, code blocks, lists, and more.

### Adding updates

Insert an updates block on any page. Once it's on the page, hover above or below an existing update to add another in sequence.

To change the date format, click the date in the block. You can display the full date, a shortened version, or numbers only (for example, 12/25/2025). On your published site, dates are written in the language of the space.

To hide the dates on your published site, click the date and turn off **Show date**. Each update keeps its date, so the order of updates and the RSS feed still work.

### Tags

Each update can have its own tags. Use the tag picker below the date to add, remove, or reorder them.

On your published site, readers can filter the updates by tag, so they can find the type of update they're looking for.

### Conditional updates

Individual updates can use [conditional content](conditional-content.md), so an entry only shows to readers who match its condition. Select one or more updates in the block, then choose **Conditional content** from the insert palette.

### Link to an update

Each update has its own anchor link based on its date. Use it to link readers straight to a specific update in a longer changelog. Headings inside an update get their own anchor links too.

### Long changelogs

Published pages with more than 50 entries in a single updates block show 20 entries per page, so long changelogs load quickly. Tag filters, links to an entry, RSS, and Markdown keep working.

### RSS feed

Any page with an updates block automatically gets an RSS feed — no extra setup required.

Your readers can open the feed from the button at the top of the page, copy the URL, and add it to their preferred reader. New updates you publish are pushed to that reader automatically.

If a page doesn't have an updates block, it won't have an RSS feed. Adding one to the page is all you need to generate it.

#### Plan availability

The updates block is available on \[paid plans]. If you don't see the option to add an updates block, check that your plan includes access to it.

#### If your feed isn't appearing

If the RSS button isn't showing on a published page, confirm that the page includes at least one updates block. The feed is tied to the presence of that block — if it's missing, the feed won't generate. If the block is in place and the feed still isn't appearing, contact [GitBook support](https://www.gitbook.com/contact).

### Example

{% updates format="full" %}
{% update date="2025-12-25" tags="beta" %}
## A brand new update

Use this block to tell users about a new update. Add any additional blocks you need inside it — images, code, lists, and more.
{% endupdate %}
{% endupdates %}

{% code overflow="wrap" %}
```markdown
{% updates format="full" %}
{% update date="2025-12-25" tags="beta" %}
## A brand new update

This block is perfect for telling users all about a brand new update to your product. You can easily add other blocks within this update block, including images, code, lists and much more.
{% endupdate %}
{% endupdates %}
```
{% endcode %}
