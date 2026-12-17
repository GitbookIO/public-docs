---
description: >-
  Every YAML frontmatter key GitBook reads and writes in Git Sync Markdown
  files, with accepted values and examples.
---

# Frontmatter reference

Git Sync stores a page's settings as YAML frontmatter at the top of its Markdown file. A file contains only the keys for settings that page uses, so it doesn't show which other settings are available.

This page lists every key GitBook reads and writes, the values each one accepts, and what happens to keys GitBook doesn't recognize.

Frontmatter sits at the very top of the file, between two `---` lines, before any content:

{% code title="page.md" %}
```markdown
---
description: Install the CLI and run your first command.
icon: terminal
hidden: true
---

# Install the CLI
```
{% endcode %}

The page title doesn't usually come from frontmatter. If your repository has a `SUMMARY.md` file, the title is the page's link text in that file. Without one, GitBook uses the heading that opens the file, and reads a `title` key in frontmatter only when the file doesn't start with a heading.

### Supported keys

| Key             | Accepted values                                         | What it does                                                                                                                                      |
| --------------- | ------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| `description`   | String, up to 200 characters                             | Sets the page description shown under the title and used in page metadata. See [Description](#description).                                       |
| `icon`          | A [Font Awesome](https://fontawesome.com/search) icon name, such as `book-open` | Sets the [page icon](../../create-content/content-structure/page/#page-icons-and-emojis).                                 |
| `hidden`        | `true`                                                  | [Hides the page](../../create-content/content-structure/page/#visibility) from the published table of contents.                                   |
| `expanded`      | `true`                                                  | [Expands the page's sub-pages](../../create-content/content-structure/page/#expand-sub-pages) in the published table of contents.                 |
| `noIndex`       | `true`                                                  | Removes the page from your site's search, from GitBook Assistant's answers, and from search engines.                                              |
| `noRobotsIndex` | `true`                                                  | Removes the page from search engines only.                                                                                                        |
| `keywords`      | List of up to 20 strings, each up to 100 characters     | Adds [search keywords](../../create-content/content-structure/page/#search-keywords) to the page. GitBook drops duplicates, ignoring case.        |
| `tags`          | List of tag slugs                                       | Adds [tags](../../create-content/content-structure/page/tags.md) to the page. See [Tags](#tags).                                    |
| `cover`         | File path or URL, or an object with `light` and `dark`  | Sets the [page cover](../../create-content/content-structure/page/#page-covers). See [Cover](#cover).                               |
| `coverY`        | Number                                                  | Sets the cover image's vertical position.                                                                                                         |
| `coverHeight`   | Number                                                  | Sets the cover's height. The default is 240, and the app allows 10 to 700.                                                                        |
| `layout`        | `docs`, `editorial`, `landing`, or an object            | Sets the [page layout](../../create-content/content-structure/page/#layout). See [Layout](#layout).                                 |
| `if`            | Expression                                              | Shows the page only to visitors who match an [adaptive content](../../publish/adaptive-content/adapting-your-content.md) condition.               |
| `vars`          | Map of names to values                                  | Defines [page variables](../../create-content/variables-and-expressions.md), available as `page.vars.<name>`.                                     |
| `tagTitle`      | String                                                  | Sets a custom title for the page's HTML `<title>` tag, in place of the page title. The sync fails if it's longer than a page title can be.        |
| `metaLinks`     | Object with `canonical` and `alternates`                | Sets the page's [canonical and alternate URLs](../../create-content/content-structure/page/#metadata-seo). See [Meta links](#meta-links). |

GitBook writes a key only when its setting is on. A value such as `hidden: false` has no effect, and GitBook removes it the next time it writes the file.

GitBook ignores an `icon` name it doesn't recognize and an `if` expression it can't parse. It doesn't report an error, and it removes the key the next time it writes the file.

### Description

A description can be up to 200 characters. GitBook removes line breaks and cuts a longer description at 200 characters when it imports the page.

The next time GitBook writes the file, it saves the shortened description to your repository. Keep descriptions within the limit so the text in your repository doesn't change.

### Tags

Each entry is the slug of a tag that exists in your space. Use a string for a standard tag. Use an object with `primary: true` on one entry to make it the page's primary tag.

```yaml
tags:
  - news
  - tag: beta
    primary: true
```

Git Sync doesn't create a tag from a frontmatter entry. Add the tag to `.gitbook/tags.yaml` first, or create it in GitBook. See [Manage tags with Git Sync](../../create-content/content-structure/page/tags.md#manage-tags-with-git-sync).

GitBook doesn't report an error for a slug that isn't in your tag library, and it keeps the entry in the file, so check each slug against `.gitbook/tags.yaml`.

An entry can't be the slug of a category. GitBook stops the import with an error that names the page and the category.

### Cover

`cover` takes a path to an image in your repository or a URL. A path is relative to the Markdown file, the same as an image in the page's content. To set different images for light and dark mode, use an object:

```yaml
cover:
  light: ../.gitbook/assets/cover-light.png
  dark: ../.gitbook/assets/cover-dark.png
coverY: -40
```

This example is for a page one folder below the repository root. Control whether the cover shows, and how, under `layout.cover`.

### Layout

Set `layout` to a preset name, or to an object for a custom layout.

```yaml
layout: landing
```

A custom layout accepts these keys:

| Key                       | Accepted values              | What it controls                                  |
| ------------------------- | ---------------------------- | ------------------------------------------------- |
| `width`                   | `default`, `wide`            | The page's content width.                         |
| `cover.visible`           | `true`, `false`              | Whether the cover shows.                          |
| `cover.size`              | `hero`, `full`, `background` | The cover's placement.                            |
| `cover.mask`              | `none`, `radial`             | The mask applied to the cover.                    |
| `title.visible`           | `true`, `false`              | The page title.                                   |
| `description.visible`     | `true`, `false`              | The page description.                             |
| `tableOfContents.visible` | `true`, `false`              | The table of contents.                            |
| `outline.visible`         | `true`, `false`              | The page outline.                                 |
| `pagination.visible`      | `true`, `false`              | The next and previous links.                      |
| `metadata.visible`        | `true`, `false`              | The page metadata.                                |
| `tags.visible`            | `true`, `false`              | The page's tags.                                  |
| `actions.visible`         | `true`, `false`              | The page actions.                                 |
| `anchors.visible`         | `true`, `false`              | The anchor links next to headings.                |

```yaml
layout:
  width: wide
  cover:
    visible: true
    size: full
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: false
  outline:
    visible: false
  pagination:
    visible: false
```

Keys you leave out use the default layout’s values. A value outside the accepted lists, such as `width: narrow`, fails the sync with a “Failed to parse Markdown content” error that names the file.

GitBook ignores a misspelled key inside `layout` without an error. It also ignores a preset name it doesn't recognize, and removes it the next time it writes the file.

### Meta links

`canonical` takes one page path or URL. `alternates` takes a list.

```yaml
metaLinks:
  canonical: https://docs.example.com/v2/install
  alternates:
    - https://docs.example.com/v1/install
```

### Unknown keys

GitBook ignores frontmatter keys that aren't in the list above. They don't change the page, and they don't appear on your published site.

When an edit made in GitBook syncs back to your repository, GitBook keeps the unknown keys already in the file. It rewrites its own keys from the page's current settings and leaves yours in place.

{% code title="page.md" %}
```markdown
---
owner: platform-team
review_by: 2027-03-01
description: Install the CLI and run your first command.
---
```
{% endcode %}

In this example, GitBook updates `description` when someone edits it in the app. `owner` and `review_by` stay as they are.

Unknown keys exist only in the repository file. GitBook rewrites the frontmatter block when it writes the file, so YAML comments and quoting style aren't preserved.

### Write valid YAML

Frontmatter must be valid YAML. Quote any value that contains a colon or another character with a meaning in YAML:

```yaml
description: "Authentication: how it works"
```

Invalid YAML fails the sync with a “Failed to parse YAML front matter” error that names the file.

GitBook may change the quoting style of a value when it writes the file. The value stays the same.
