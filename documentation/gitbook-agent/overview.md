---
description: >-
  Work with an AI teammate to keep your documentation accurate, complete, and up
  to date
---

# Overview

GitBook Agent is an AI teammate that works alongside you. It helps you keep your documentation accurate, complete, and current. GitBook Agent is deeply integrated into GitBook. You don’t need new workflows to use it.

{% hint style="info" %}
If you edit your docs locally with an AI assistant, use [GitBook’s skill.md file](../docs-as-code/ai-coding-assistants-and-skillmd.md).
{% endhint %}

### What can GitBook Agent do?

GitBook Agent can:

* **Write docs based on a prompt:** Ask GitBook Agent to update a page, rename a product, or make any other change you need.
* **Import content into GitBook:** Attach files like PDFs and Microsoft Word documents in a GitBook Agent conversation. GitBook Agent extracts and formats the content into pages in your section.
* **Plan and implement bigger changes:** Describe what you need. GitBook Agent opens a change request, explains its edits, responds to feedback, and implements the plan you create together.
* **Follow your style guide:** Define your team's writing rules in a [style guide](../create-content/styleguide/), and GitBook Agent treats it as the source of truth when writing or reviewing content.
* **Follow custom, site-level instructions:** Give GitBook Agent site-specific instructions, such as how to add links or which block types to avoid.
* **Translate your documentation:** Choose the content you want to translate, select a language, and GitBook Agent localizes your docs.
* **Summon from a comment:** Add a comment to any block on your page, type `@gitbook`, and tell GitBook Agent what you need.
* **Review change requests:** Add GitBook Agent as a reviewer on your change request. It can act as a docs linter, flag style guide issues, and suggest or fix errors.
* **Split big tasks across background agents:** For tasks that need a lot of reading, GitBook Agent hands parts of the work to background agents that run in parallel.

#### Background agents

When a task has independent parts that each need a lot of reading, such as comparing how several spaces document one topic, GitBook Agent can start background agents to work on them in parallel. Each background agent reads and searches your content, then reports back. GitBook Agent combines the reports into one answer and makes any edits itself.

Each background agent appears as a card in the conversation. Open a card to read that agent's conversation.

Background agents can't edit content or ask you questions. Up to 5 run at a time, and up to 30 per conversation.

#### Approving sensitive actions

GitBook Agent asks for your approval before it runs a sensitive action. An approval card in the conversation shows what the action affects. These actions need approval:

* Publishing a site
* Changing who can see a site
* Inviting members
* Connecting outside services
* Reading site credentials

#### Content gaps

{% hint style="warning" %}
**Content gaps is in beta.**

Head to [content-gaps.md](../analytics/content-gaps.md "mention") to learn more.
{% endhint %}

GitBook Agent can also connect to the signals your team uses to understand your product and your customers’ needs: support conversations, tickets, and threads from your connected tools.

With this context, GitBook Agent can identify gaps, propose updates, and generate docs changes automatically.

As your docs evolve with your product, your customers get the right information when they need it.

### Explore GitBook Agent’s features

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>Write with GitBook Agent</strong></td><td>Create content from a prompt, or edit a single block</td><td><a href="write-and-edit-with-ai.md">write-and-edit-with-ai.md</a></td></tr><tr><td><strong>Review with GitBook Agent</strong></td><td>Ask GitBook Agent to check your work for spelling, grammar, and style</td><td><a href="review-change-requests-with-gitbook-agent.md">review-change-requests-with-gitbook-agent.md</a></td></tr><tr><td><strong>Translate your docs site</strong></td><td>GitBook Agent can create auto-updating localizations</td><td><a href="translations.md">translations.md</a></td></tr></tbody></table>

### Add a style guide and custom instructions

You can configure GitBook Agent with your team’s style guide and with custom instructions for your organization and for each site. GitBook Agent uses all of them whenever it creates or edits content for that site. If they conflict, the style guide wins.

* **Style guide:** click **Style guide** in your site’s sidebar, then click **Set up**. Put the writing rules you want GitBook Agent to enforce here. For details, see [Style guide](../create-content/styleguide/).
* **Organization instructions:** open your organization settings, open **GitBook Agent**, and add your instructions under **Custom instructions**. GitBook Agent applies them to every site in the organization. Use them for context that applies to all your docs, such as your product names and audience.
* **Site instructions:** open your site’s **Settings → Agents** and add your instructions in the custom instructions field. GitBook Agent follows them together with your organization’s. Use them for directions that only apply to that site, such as how to add links or which block types to avoid.

To decide which rule goes where, see [Style guides and custom instructions](../create-content/styleguide/how-gitbook-agent-enforces-your-style-guide.md#style-guides-and-custom-instructions).

You can also open the site’s **Agents** settings from a change request. Open GitBook Agent, then open **Conversation options** and click **Configure GitBook Agent** <picture><source srcset="../.gitbook/assets/25_01_10_settings_icon_dark.svg" media="(prefers-color-scheme: dark)"><img src="../.gitbook/assets/25_01_10_settings_icon_light.svg" alt=""></picture>.

#### Custom instructions example

Here’s an example of the custom instructions you can add in GitBook Agent’s settings.

{% code overflow="wrap" %}
```
You are a technical writer at Stripe. Use clear, direct language and prioritize accuracy over flourish. For guides, always introduce the concept with a one-sentence summary and break content into well-structured sections. For quickstarts, always use a stepper and keep every step action-first and concise.
```
{% endcode %}

### FAQs

<details>

<summary>How does GitBook Agent use my data?</summary>

We follow our data protection practices to keep your data private.

GitBook Agent does not use your data to train AI models. We share the information you add to GitBook Agent with OpenAI only to provide GitBook Agent. See OpenAI’s privacy policy for more information.

</details>

<details>

<summary>How much does GitBook Agent cost?</summary>

GitBook Agent is free for all plans while in beta. If you’re not on Pro and not on a trial, free usage includes 10 messages per week.

[Translations](translations.md) are priced separately as a monthly add-on. Visit [the pricing section](translations.md#pricing) to find out more.

</details>

<details>

<summary>Can I override the default tone of GitBook Agent’s output?</summary>

Yes. You can override GitBook Agent’s default personality and tone.

If you want more detailed output, or a specific style or tone, tell GitBook Agent in site-level instructions or in a prompt in a change request.

</details>
