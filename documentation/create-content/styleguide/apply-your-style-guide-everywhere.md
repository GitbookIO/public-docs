---
description: >-
  Keep content consistent whether GitBook Agent writes it, your own AI tool
  sends it through GitBook MCP, or it arrives in a pull request.
---

# Apply your style guide everywhere

Content reaches your docs in more than one way. GitBook Agent writes it, your own AI tool sends it through GitBook MCP, or it arrives in a pull request through Git Sync. A workflow follows your writing rules only when it can read them, so where you keep your rules decides which workflows follow them.

## Choose where your rules live

| Where your rules live | What reads them | What GitBook can review |
| --- | --- | --- |
| A [GitBook style guide](README.md) attached to your site | GitBook Agent, on every task. Your own AI tool, when you tell it to. | Change requests and whole spaces |
| A skill or a file in your repository, such as `AGENTS.md` | Your own AI tool, wherever the skill is installed or the repository is open | None. GitBook reviews only against a style guide. |
| Nowhere yet | Nothing | None |

Every workflow on this page works without a style guide. If you keep rules in more than one place, choose one as the source and point the others to it, because a copy falls out of date as soon as you edit the original.

## How each workflow gets your rules

| Workflow | How it gets your rules | Reviewed before it merges |
| --- | --- | --- |
| GitBook Agent writes or edits content, in the app or from a channel | Automatically, from your style guide and [custom instructions](../../gitbook-agent/overview.md#add-a-style-guide-and-custom-instructions) | When your site has a style guide and you request a style guide review on the change request |
| Your own AI tool opens a change request through [GitBook MCP](../../docs-as-code/gitbook-mcp.md) | When you tell the AI tool where your rules are | When your site has a style guide and you request a style guide review on the change request |
| A pull request merges through [Git Sync](../../docs-as-code/git-sync/README.md) | When the author, or the author's AI tool, reads your rules | No. Git Sync brings the content in without a change request. |

## Use a GitBook style guide

A style guide is the only place GitBook Agent both follows and reviews against. For how it reads and enforces your rules, see [How GitBook Agent enforces your style guide](how-gitbook-agent-enforces-your-style-guide.md).

### Request a style guide review on every change request

A style guide review works the same way for every change request, whether a teammate, GitBook Agent, or your own AI tool opened it. GitBook Agent appears as a suggested reviewer, tagged **Style guide review**.

The review doesn't start on its own. Request it on each change request. See [Request a style guide review on a change request](check-content-against-your-style-guide.md#request-a-style-guide-review-on-a-change-request).

### Point your own AI tool to your style guide

Your style guide is a space in your organization. An AI tool that's connected through GitBook MCP can read it, but only when you tell it to. [GitBook skills](../../docs-as-code/ai-coding-assistants-and-skillmd.md) teach an AI tool how GitBook works. They don't contain your writing rules.

Tell the AI tool to read your style guide in one of these places:

* **In your prompt:** ask the AI tool to read your GitBook style guide before it writes. This applies to one conversation.
* **In your repository's instructions file:** add the instruction to a file your AI tool reads at the start of every session, such as `AGENTS.md`. This applies to everyone who works in the repository.
* **In a skill your team writes:** have the skill read your style guide and check the AI tool's work against it. This applies wherever the skill is installed.

For example, in `AGENTS.md`:

```markdown
## Writing style

Before you write or edit documentation, read our style guide in GitBook
through GitBook MCP. Follow every rule that has a numbered ID. If you can't
read the style guide, say so before you make changes.
```

An AI tool that isn't connected to GitBook MCP can't read your style guide.

### Check content that arrives through Git Sync

A pull request that merges through Git Sync isn't reviewed against your style guide before it merges. To keep this content consistent:

1. Add the instruction above to your repository, so AI tools that edit your files read your style guide first.
2. Run a site check after pull requests merge. A site check reviews the spaces you choose and opens a change request with fixes. See [Run a style guide check across your site](check-content-against-your-style-guide.md#run-a-style-guide-check-across-your-site).

## Keep your rules in a skill or a repository file

Your team may already keep its writing rules in a skill of its own, or in a file such as `AGENTS.md` in your repository. Your own AI tool follows these rules while it writes, in a pull request or through GitBook MCP.

GitBook doesn't review against these rules. To check content before it merges, use your own process:

* **In pull requests:** review the content in your Git provider, or have your skill check the AI tool's work against your rules before it opens the pull request.
* **In change requests:** review the change request yourself. A style guide review isn't available without a style guide.

GitBook Agent doesn't use skills. For GitBook Agent to follow the same rules, add them to [custom instructions](../../gitbook-agent/overview.md#add-a-style-guide-and-custom-instructions), or move them to a style guide and point your skill or file to it.

## Work without written rules

You don't need to set anything up. GitBook Agent and [GitBook skills](../../docs-as-code/ai-coding-assistants-and-skillmd.md) still produce valid GitBook blocks and formatting. Wording and structure can vary from one author to the next.

When you're ready to write your rules down, see [Style guide](README.md).
