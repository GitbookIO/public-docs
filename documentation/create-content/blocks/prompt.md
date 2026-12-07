---
description: Add a prompt block to a page to share reusable AI prompts
---

# Prompt

Prompt blocks let you share reusable AI prompts in your docs. Readers can copy the prompt in one click, or open it in a supported AI tool.

### Add a prompt block

1. On an empty line, type `/`.
2. Click **Prompt** in the insert menu.
3. Add the block content and settings.

### Prompt block fields

Each prompt block includes these fields:

* **Description**: A short summary of what the prompt does.
* **Icon**: An optional icon that helps readers scan the block.
* **Prompt**: The prompt text you can copy or send to an AI tool.

The prompt field supports Markdown, so you can structure longer prompts with headings, lists, and other formatting.

### Prompt options

To change a prompt block's options, open the **Options menu** <picture><source srcset="../../.gitbook/assets/25_01_10_options_dark.svg" media="(prefers-color-scheme: dark)"><img src="../../.gitbook/assets/25_01_10_options_light.svg" alt="The Options menu icon in GitBook"></picture> to the left of the block.

#### Open in AI providers

The **Open in AI providers** toggle controls whether the block shows a menu of AI tools that can open the prompt directly.

If you enable this setting, readers can open the prompt from the provider menu in published docs.

If you leave this setting unset, GitBook derives its initial value from the site-level **Open in AI providers** page action. You can manage that setting in [Extra configuration](../../manage-your-site/customization/extra-configuration.md#open-in-ai-providers).

#### Default visibility

The **Default visibility** setting controls how much of the prompt readers can see initially.

Choose **Hidden** to hide the prompt. Choose **Partially visible** for a 10-line preview, or **Fully visible** for the full prompt.

### Example

Use a prompt block when you want readers to reuse a prompt exactly as written. For example:

{% prompt description="Example prompt" icon="rectangle-terminal" defaultExpanded="full" %}
```markdown
Summarize the key changes in this release note. Group the response into: new features, breaking changes, and recommended next steps. Keep the answer under 150 words.
```
{% endprompt %}

### When to use a prompt block

Prompt blocks work well for:

* Reusable prompts for support, onboarding, or troubleshooting
* Prompt templates for summaries, analysis, or drafting
* Workflows that start in your docs and continue in an AI tool

### Best practices

Write prompts the same way you want readers to use them:

* State the task clearly.
* Define the output format.
* Add constraints like length, tone, or required inputs.

### Published docs behavior

On a published page, a prompt block helps readers move faster.

* **Copy prompt** copies the full prompt to the clipboard.
* When **Open in AI providers** is on, the dropdown next to **Copy prompt** lists the AI tools readers can open the prompt in.

## Representation in Markdown

{% code overflow="wrap" %}
````markdown
{% prompt description="Example prompt" icon="rectangle-terminal" openInAIProviders="true" defaultExpanded="full” %}
```markdown
Summarize the key changes in this release note. Group the response into: new features, breaking changes, and recommended next steps. Keep the answer under 150 words.
```
{% endprompt %}
````
{% endcode %}
