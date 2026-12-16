---
description: >-
  Keep content consistent whether GitBook Agent writes it, your own AI tool
  sends it through GitBook MCP, or it arrives in a pull request.
---

# Apply your style guide everywhere

Content reaches your docs in more than one way. GitBook Agent writes it, your own AI tool sends it through GitBook MCP, or it arrives in a pull request through Git Sync. GitBook Agent follows your style guide automatically. The other workflows follow it only when you set them up to.

## How each workflow gets your rules

| Workflow | How it gets your rules | Reviewed before it merges |
| --- | --- | --- |
| GitBook Agent writes or edits content, in the app or from a channel | Automatically. The Agent reads your style guide on every task. | When you request a style guide review on the change request |
| Your own AI tool opens a change request through [GitBook MCP](../../docs-as-code/gitbook-mcp.md) | When you tell the AI tool to read your style guide | When you request a style guide review on the change request |
| A pull request merges through [Git Sync](../../docs-as-code/git-sync/README.md) | When the author, or the author's AI tool, reads your style guide | No. Git Sync brings the content in without a change request. |

## Keep your rules in one place

Keep your writing rules in your style guide, and point other tools to it. Don't copy the rules into prompts, skills, or files in your repository, because a copy falls out of date as soon as you edit the style guide.

GitBook Agent reviews only against your style guide. For how it reads and enforces your rules, see [How GitBook Agent enforces your style guide](how-gitbook-agent-enforces-your-style-guide.md).

## Request a style guide review on every change request

A style guide review works the same way for every change request, whether a teammate, GitBook Agent, or your own AI tool opened it. GitBook Agent appears as a suggested reviewer, tagged **Style guide review**.

The review doesn't start on its own. Request it on each change request. See [Request a style guide review on a change request](check-content-against-your-style-guide.md#request-a-style-guide-review-on-a-change-request).

## Point your own AI tool to your style guide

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

## Check content that arrives through Git Sync

A pull request that merges through Git Sync isn't reviewed against your style guide before it merges. To keep this content consistent:

1. Add the instruction above to your repository, so AI tools that edit your files read your style guide first.
2. Run a site check after pull requests merge. A site check reviews the spaces you choose and opens a change request with fixes. See [Run a style guide check across your site](check-content-against-your-style-guide.md#run-a-style-guide-check-across-your-site).
