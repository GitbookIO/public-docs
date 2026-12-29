---
description: Use a coding agent and GitBook skills to update your documentation.
---

# Work on your site with an AI agent

Use a coding agent with GitBook skills to plan and make a reviewable site update.

### Before you begin

You need:

* A coding agent that supports Agent Skills.
* The GitBook CLI installed and signed in.
* Access to the GitBook organization and site you want to update.

### Install the GitBook skills

In Claude Code 2.1.275 or later, enter the following command to install the GitBook plugin:

```text
/plugin install gitbook --marketplace GitbookIO/gitbook-skills
```

The plugin installs the GitBook skills and the GitBook MCP server.

If you use Claude Code earlier than 2.1.275 or another assistant, run the following command from the repository where you work with your agent:

```bash
npx skills add GitbookIO/gitbook-skills
```

The installed skills give your agent GitBook-specific instructions. If you installed the skills under their previous names, see [how to replace skills with previous names](../../../documentation/docs-as-code/ai-coding-assistants-and-skillmd.md#replace-skills-with-previous-names).

See the [GitBook skills repository](https://github.com/GitbookIO/gitbook-skills) for available skills.

### Give the agent a focused task

In your agent, enter a request like this:

{% prompt description="Review content" defaultExpanded="partial" %}
```markdown
Use the GitBook skills to review our site’s getting-started content.

Propose updates for outdated setup steps.

Create a change request for review. Do not merge it.
```
{% endprompt %}

Name the site, space, pages, and desired outcome in your prompt.

Ask the agent to create a change request when you need review before publishing.

### Review the proposed changes

Open the generated change request in GitBook.

Check its diff, links, and examples. Merge it when the update is ready to publish.

### Continue building

Use the same workflow for larger changes:

* Create a new space or site.
* Update related pages in one change request.
* Identify broken links or incomplete setup steps.
