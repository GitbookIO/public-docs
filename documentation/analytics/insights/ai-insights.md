---
description: >-
  See what your visitors ask AI Assistant, how well your content answers them,
  and where your docs fall short
---

# AI Assistant

The **AI Assistant** report shows what your visitors ask and how effectively [AI Assistant](../../ai-for-your-readers/gitbook-ai-assistant.md) answers them using your content.

To open it, go to **Analyze → AI Assistant** in your site’s sidebar.

Four metrics summarize the period you selected:

* **Questions asked**: the questions visitors put to the Assistant.
* **Answered**: the share of questions the Assistant resolved.
* **Helpful**: how visitors rated the answers they got.
* **Savings**: the estimated support effort avoided by answering those questions.

The **Questions asked over time** chart shows questions from **Humans** and from **AI agents** as separate series. Switch between **Questions** and **People asking** to change what the chart counts.

See [.](./ "mention") for filters, time periods, and comparing periods.

<figure><img src="../../.gitbook/assets/26_09_11_analytics_ai-assistant.png" alt="The AI Assistant report showing questions asked, answered rate, helpfulness, savings, and question activity over time"><figcaption><p>The AI Assistant report.</p></figcaption></figure>

## Topics

GitBook groups questions into **topics**, so you can read what your visitors want at the level of a subject rather than one question at a time. Each topic shows how it performs over time and how much of your traffic it represents.

Click a topic to open its detail view and see every question in it, grouped by **Type** or **Recency**. Use this to review recurring needs, spot documentation gaps, and understand whether your site answers questions in that area successfully.

## Breakdowns

Four cards break the period down by **Answered** (whether the response solved the question), **Categories** (the type of question asked), **Channels** (where the Assistant was used: your site, the [Docs Embed](../../publish/embedding/), or a connected tool), and **Visitor type** (whether a person, an AI agent, or a bot asked: **Humans**, **AI agents**, **Bots**, or **Unknown**). Click any value, or choose **Filter by this value**, to filter the whole report by it.

## Questions

The **Questions** card lists every question put to the Assistant. Click one to see how GitBook handled it and which content supported the response.

To find specific questions, type in **Search questions…** in the **Questions** card.

To see what visitors ask about one page, click **Filter** and choose **Page**. The report then shows only questions whose answers cite that page. The API offers the same filter through the `citedPage` parameter.

The **Filter** menu also includes **Only relevant questions**, **Unanswered questions**, **Visitor type**, **Authenticated visitor**, **Relevance**, **Answered**, **Channel**, and **Topic**.

Each question shows whether a person or an AI agent asked it. You can also filter the report by signed-in and anonymous visitors to compare how often AI Assistant answers each group.

In the detail view, use the previous and next arrows to step through questions, then return to the same place in the questions table. Analytics filters, such as a campaign filter, stay in place when you move between reports.

At the top of the detail view, you can review the question itself, how often visitors asked it, its type, and the topics it belongs to.

Site admins can delete a question, for example when a visitor has pasted sensitive data into it. Click the **Delete question** icon in the question’s row, or **Delete** in its detail view, then confirm. Deleting a question also deletes every answer recorded for it, and it can’t be undone.

### Conversations and answer quality

Below the summary, you can review the conversations tied to the question and see whether GitBook answered it fully, partially, or not at all. The conversation panel also shows the full Assistant exchange, including any follow-up questions and responses.

### Sources and context

The sources section shows which pages, records, or [connected content](../../ai-for-your-readers/connections.md) GitBook used to answer the question. Use this to verify the AI drew from the right content — and to find places where relevant pages exist but weren’t surfaced.

### Export questions and answers

From the Questions card, click **Export as CSV** and choose what to download:

* **Questions summary**: one row per question, with its totals.
* **Answers detail**: one row per answer, with its topics, resolution, helpfulness, relevance, thumb feedback, channel, and language. Use it to see what the Assistant replied and whether the answer landed.

## FAQ

<details>

<summary><strong>How do I use the AI Assistant report?</strong></summary>

It gives your team an overview of how visitors interact with your documentation when searching for answers.

Filtering the report helps you identify content gaps. You can filter for the following:

* The questions visitors ask most often
* Questions visitors search for that don’t have answers
* Topics your documentation doesn’t cover

Addressing these gaps helps visitors find answers more quickly — and understand your product faster.

{% hint style="info" %}
[content-gaps.md](../content-gaps.md "mention") collects these gaps into a ranked list, and GitBook Agent can open a change request to fill one.
{% endhint %}

</details>

<details>

<summary><strong>How is “Savings” calculated?</strong></summary>

It’s an estimate, based on the assumption that one in five answered questions would otherwise have become a support ticket. An organization admin can set the cost of a support ticket, or a support hour, through the API to make the estimate reflect your team. Treat it as an order of magnitude rather than an exact figure.

</details>
