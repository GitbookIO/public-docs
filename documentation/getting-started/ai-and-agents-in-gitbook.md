---
description: >-
  Learn which AI features help you write docs, which serve your readers, and how
  GitBook Agent, GitBook MCP, and agent skills fit together
---

# AI and agents in GitBook

AI appears in two places in GitBook. Some features help you and your team write and maintain your docs. Others help your readers, and the AI tools they use, find answers in your published site.

This page explains what each feature is and when to use it. Each section links to the page that covers setup.

## Write and maintain your docs

Choose a feature based on where you work.

| Where you work | What to use | What it does |
| --- | --- | --- |
| In the GitBook app | [GitBook Agent](../gitbook-agent/overview.md) | Drafts, edits, reviews, and translates content in the editor and in change requests. |
| In Slack, GitHub, Linear, or Jira | [Channels](../gitbook-agent/channels.md) | Lets your team mention `@GitBook` to open change requests from the tool where the work starts. |
| In your own AI tool, such as Claude, ChatGPT, or Codex | [GitBook MCP](../docs-as-code/gitbook-mcp.md) and [agent skills](../docs-as-code/ai-coding-assistants-and-skillmd.md) | Lets that tool create and edit GitBook content from outside the GitBook app. |

GitBook Agent and Channels are part of GitBook. They follow your [style guide](../create-content/styleguide/README.md) and any [custom instructions](../gitbook-agent/overview.md#add-a-style-guide-and-custom-instructions) you set.

## Use your own AI tool

An AI tool that isn't part of GitBook works with it through two things. Each one does a different job, and you install them separately.

* **GitBook MCP gives your AI tool access.** It connects the tool to your GitBook organization, so it can create sites, open change requests, and edit pages.
* **Agent skills give your AI tool instructions.** Skills are files you install in the tool. They describe GitBook's Markdown, blocks, and configuration files, and workflows such as change requests.

Connecting GitBook MCP doesn't install agent skills, and installing skills doesn't connect GitBook MCP. Each works alone, but they work best together:

* **GitBook MCP alone:** your AI tool can read and change content, with less guidance on which blocks and formatting to use.
* **Skills alone:** your AI tool can write GitBook Markdown, but can't act in GitBook.

If your docs live in a Git repository, your AI tool can edit the Markdown files there, and [Git Sync](../docs-as-code/git-sync/README.md) brings the changes into GitBook. In this setup, the `write-docs` skill is enough to write pages.

{% hint style="info" %}
Agent skills are for AI tools that run outside GitBook. GitBook Agent doesn't use skills, and follows your [style guide](../create-content/styleguide/README.md) and [custom instructions](../gitbook-agent/overview.md#add-a-style-guide-and-custom-instructions) instead.
{% endhint %}

## Serve your readers and their AI tools

These features work on your published site.

| Feature | Who uses it | What it does |
| --- | --- | --- |
| [AI Assistant](../ai-for-your-readers/gitbook-ai-assistant.md) | Your readers | Answers questions about your docs in your published site, or embedded in your website or product. |
| [MCP server for published docs](../ai-for-your-readers/mcp-servers-for-published-docs.md) | Your readers' AI tools | Lets tools such as Claude or Codex search and read your published docs. |
| [LLM-ready docs](llm-ready-docs.md) | AI tools and crawlers | Publishes Markdown versions of your pages, plus `llms.txt` and `llms-full.txt` indexes. |

GitBook creates the MCP server and the LLM-ready formats for every published site. You enable AI Assistant in your site's settings, and it uses AI credits.

Channels can also run AI Assistant in Slack and other tools, to answer questions from your team or your users.

## The two MCP servers

GitBook has two MCP servers. They serve different people and expose different content.

| | GitBook MCP | MCP server for published docs |
| --- | --- | --- |
| Who it's for | You and your team | Your readers |
| What it can do | Read and change content in your organization | Read your published docs |
| Where it lives | `https://mcp.gitbook.com/mcp` | `{docs-site-url}/~gitbook/mcp` |
| Sign-in | Your GitBook account | Only if your site uses authenticated access |

## Where to start

* **To write in the GitBook app:** start with the [GitBook Agent overview](../gitbook-agent/overview.md).
* **To update docs from Slack, GitHub, Linear, or Jira:** set up [Channels](../gitbook-agent/channels.md).
* **To use your own AI tool:** connect [GitBook MCP](../docs-as-code/gitbook-mcp.md), then add [agent skills](../docs-as-code/ai-coding-assistants-and-skillmd.md).
* **To give readers answers in your docs:** enable [AI Assistant](../ai-for-your-readers/gitbook-ai-assistant.md).
* **To make your docs easier for AI tools to read:** see [LLM-ready docs](llm-ready-docs.md).
