---
description: Make your published docs easier for AI tools to discover, read, and use
---

# LLM-ready docs

GitBook automatically publishes AI-friendly formats for your docs site.

They help large language models (LLMs), coding agents, and AI search systems. These tools can discover and retrieve accurate documentation without parsing HTML.

## Markdown pages

Append `.md` to any published page URL to view its Markdown. Markdown gives AI tools structured content without the surrounding HTML.

For the root landing page, add `/.md` to the site URL. For example, `https://gitbook.com/docs` becomes `https://gitbook.com/docs/.md`. If your site is published at a domain root, use `https://docs.example.com/.md`.

<a href="https://gitbook.com/docs/getting-started/llm-ready-docs.md" class="button primary">Check out the .md file for this page</a>

AI tools can also request Markdown from the page URL itself. Send the request with an `Accept: text/markdown` header, and GitBook returns the Markdown version instead of HTML.

Each HTML page points to its Markdown version with a `<link rel="alternate" type="text/markdown">` tag. Each page response also includes a `Link` header that points to the site's `llms.txt`.

## llms.txt

[llms.txt](https://llmstxt.org/) is a proposed standard for LLM-friendly web content. Append `/llms.txt` to your docs site's root URL.

It lists every published page with a Markdown version. AI tools can use this index to discover your documentation. Each entry shows the page title, its Markdown URL, and the page description.

GitBook also serves a smaller index for each part of your site. Append `/llms.txt` to the URL of a site section, a variant, or any page that has subpages. For example, `https://gitbook.com/docs/developers/llms.txt` lists only the pages in the Developers section. The root `llms.txt` links to these smaller indexes.

If your site has a [description](../manage-your-site/customization/icons-colors-and-themes.md#description), llms.txt opens with it as a summary, so AI tools know what the site covers before they read the index.

On large sites, GitBook splits the index once it passes 100,000 characters. The root `/llms.txt` then links to smaller llms.txt files for the parts it leaves out, such as `<section>/llms.txt` for a section, so AI tools load less irrelevant content.

<a href="https://gitbook.com/docs/llms.txt" class="button primary">Check out the /llms.txt for the GitBook docs</a>

## llms-full.txt

Append `/llms-full.txt` to your docs site's root URL. This file includes your full documentation content in one place. It is only served from the site root.

GitBook splits large sites into several parts. Each part ends with a **Next Page** link to the following part, such as `/llms-full.txt/1`. AI tools need to follow these links to read the full site.

Hidden pages are included in `llms-full.txt`. Hiding a page only removes it from the published table of contents.

<a href="https://gitbook.com/docs/llms-full.txt" class="button primary">Check out the /llms-full.txt file for the GitBook docs</a>

## MCP server for published docs

GitBook exposes a Model Context Protocol (MCP) server for every published docs site. Compatible tools can discover and retrieve your docs as structured resources.

Hidden pages remain available through the site’s MCP server. Hiding a page only removes it from the published table of contents.

Append `/~gitbook/mcp` to your docs site's root URL. For example, GitBook's MCP server is `https://gitbook.com/docs/~gitbook/mcp`.

{% hint style="info" %}
Opening this URL in a browser returns an error. Use a tool that can make HTTP requests.
{% endhint %}

Learn more in [MCP servers for published docs](../ai-for-your-readers/mcp-servers-for-published-docs.md).

## Asking questions over HTTP

AI tools can ask your docs a question with a plain HTTP request. This works on sites with [AI Assistant](../ai-for-your-readers/gitbook-ai-assistant.md) enabled, and it needs no MCP connection.

Send a `GET` request to any Markdown page URL with the `ask` and `goal` query parameters:

```
GET https://gitbook.com/docs/index.md?ask=<question>&goal=<user_goal>
```

| Parameter | Description |
| --------- | ----------- |
| `ask` | The question to answer. Write it in natural language and make it self-contained. |
| `goal` | What the user is ultimately trying to achieve. GitBook uses it to tailor the answer. |

The response is Markdown. It contains a direct answer and links to the source pages.

GitBook describes this endpoint in `llms.txt`, in `llms-full.txt`, and at the end of every Markdown page. AI tools that read any of these formats can find it without extra setup.

## robots.txt and content signals

GitBook generates a `robots.txt` file for every published site. The file includes a [`Content-Signal`](https://contentsignals.org/) line that tells crawlers how they can use your content.

| Site | Content signal |
| ---- | -------------- |
| Public and indexed by search engines | `ai-train=yes, search=yes, ai-input=yes` for all crawlers |
| Public and not indexed by search engines | `ai-train=no, search=no, ai-input=yes` for `ChatGPT-User`, `Claude-User`, and `Perplexity-User`. All other crawlers are disallowed. |
| Not public | All crawlers are disallowed. |

On a public site that isn't indexed, AI assistants can still fetch a page when a reader asks them to. Search engines and training crawlers stay blocked.

## Optimizing your docs for AI

GitBook handles the delivery layer. Your writing shapes the quality of AI answers.

Write content that AI tools can interpret reliably:

* Give each page a clear purpose.
* Add a [page description](../create-content/content-structure/page/README.md) to every page. AI tools read it in `llms.txt` to decide which pages to fetch.
* Start each page with a sentence that says what the page covers.
* Use descriptive headings and short sections.
* State constraints, defaults, and requirements directly.
* Include concrete examples and exact values.
* Add alt text to images, and repeat important values in text.
* Update content when your product changes.

These practices improve retrieval, reduce ambiguity, and help people find answers.

### Keeping translations aligned

If you publish in multiple languages, keep each translation aligned with its source.

[Translations](../gitbook-agent/translations.md) let you localize content with GitBook Agent. When source content changes, GitBook can keep translated versions aligned.

### Measuring AI traffic

Use the [Agents & MCP](../analytics/insights/agents-and-mcp.md) report in site analytics to track traffic from LLMs and MCP clients.
