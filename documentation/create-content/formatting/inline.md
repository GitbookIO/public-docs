---
vars:
  inlineExampleProduct: GitBook
description: Use the inline palette to add images, links, math & TeX, and more
---

# Inline content

<figure><img src="../../.gitbook/assets/26_01_22_inline-palette@2x.png" alt="A GitBook screenshot showing inline content options"><figcaption><p>Add inline elements to your content.</p></figcaption></figure>

The inline palette lets you add extra content to your text block without moving your hands away from the keyboard. Hit `/` on any text block to open the inline palette. The forward slash will be replaced by the content you choose to insert.

## Annotations

With annotations, you can add extra context to your words without breaking the reader’s train of thought. You can use them to explain the meaning of a word, insert extra information, and more. Readers can hover over the annotated text to show the annotation above the text.

### Create an annotation

To create an annotation, select the text you would like to annotate and click the **Annotate** option in the context menu. Once you’ve written your annotation, click outside of it to continue writing in the text block.

An annotation is a **Definition** by default, which underlines its text. To show the text as normal text followed by an info icon instead, set **Type** to **Note** in the annotation form.

### Markdown representation

You can write content as [Markdown footnotes](https://www.markdownguide.org/extended-syntax/#footnotes) to add them as annotations in GitBook. Footnote indicators should appear immediately after the word you wish to annotate; they should not appear after punctuation marks or other symbols.

```markdown
Here's a simple footnote[^1], and here's a longer one[^bignote].

[^1]: This is the first footnote.

[^bignote]: Here's one with multiple paragraphs and code.

    Indent paragraphs to include them in the footnote.

    `{ my code }`

    Add as many paragraphs as you like.
```

A note is written as a footnote link with the title `note`:

```markdown
[Apply redactions](#user-content-fn-1 "note")[^1]
```

### Rendered example

The Markdown source creates an annotation on the referenced text:

```markdown
Annotations add extra context[^annotation-example].

[^annotation-example]: Hover over “extra context” to read this annotation.
```

It renders as follows. Hover over the annotated text to preview the annotation:

[Annotations add extra context.](#user-content-fn-1)[^1]

## Images

Inline images will sit alongside your text on the page.

By default, images are set to their original size with a maximum width of 300px. You can change the size by clicking the image to open the formatting palette, then choosing one of the three options:

1. **Inline size:** The image is proportionally sized to the font — great for icons and badges.
2. **Original size:** The image will remain inline at its original size, with a maximum width of 300 pixels.
3. **Convert to block:** This turns an inline image into an image block, which is as wide as your content.

{% hint style="info" %}
Image blocks offer more options, including more sizes and the ability to add a caption — but will not appear inline with your text.
{% endhint %}

### Representation in Markdown

{% code overflow="wrap" %}
```markdown
Here is an inline image: <img src=".gitbook/assets/GitBook - Dark.jpg" alt="Dark version of GitBook logo" data-size="line">
```
{% endcode %}

It renders as follows: Here is an inline image: <img src="../../.gitbook/assets/26_01_22_inline-palette@2x.png" alt="GitBook logo" data-size="line">

## Emojis

You can add emojis by hitting `/` to open the inline palette. Alternatively, type `:` and a list of emojis will pop up directly in line — you can start typing the name of an emoji to narrow down the selection.

### Representation in Markdown

{% code overflow="wrap" %}
```markdown
:house:
:smile:
:dog:
```
{% endcode %}

They render as follows: :house: :smile: :dog:

## Links

You can insert three different types of links:

* [Relative links](inline.md#relative-links)
* [Absolute links](inline.md#absolute-links)
* [Email address `mailto` links](inline.md#email-address-mailto-links)

### Relative links

Relative links are links created by linking to pages that already exist in your section. The advantage of using relative links is that if the page's URL, name, or location changes, its reference will be kept up to date — so you’ll end up with fewer broken links.

Here’s how to insert a relative link:

1. Click somewhere in your paragraph where you want to insert the link, or select some text.
2. Hit / to open the inline palette and choose Link, click the **Link** button in the context menu, or hit **⌘ + K**.
3. Start typing the title of the page you want to link to.
4. Select the page from the drop-down search results.
5. Hit `Enter`.

The link picker has filters, so you can show only content from the current site and hide drafts.

#### Relative paths

You can also type a relative path, such as `./faq` or `../guides/install#setup`, in a link or a button. Start typing `./` or `../` and the link picker suggests paths and headings.

A relative path resolves from the page that displays it, the same way a relative URL works on the web. Relative paths are especially useful in [reusable content](../reusable-content.md#link-to-pages-with-relative-paths), where one link can point to the matching page in every space that uses the content.

{% hint style="warning" %}
A relative path points to a slug, not a page, so it breaks if that slug changes.
{% endhint %}

### Absolute links

Absolute links are external links that you can copy and paste into your content. They're great when you want to link to something outside your documentation.

To insert an absolute link:

1. Click somewhere in your paragraph where you want to insert the link, or select some text.
2. Hit / to open the inline palette and choose Link, click the **Link** button in the context menu, or hit **⌘ + K**.
3. Paste the URL you want to link to.
4. Hit `Enter`.

{% hint style="info" %}
External links open in the same tab by default, following [W3C accessibility guidance](https://www.w3.org/TR/WCAG20-TECHS/G200.html). Change this in [**External links**](../../manage-your-site/customization/extra-configuration.md#external-links) or for a single link.
{% endhint %}

### Email address mailto links

Email address `mailto` links are useful when you want your visitors to click on a link that will open up their default email client and fill in the `To` field with the email address of your link, so they can write an email to send.

Here’s how to insert an email address `mailto` link:

1. Click somewhere in your paragraph where you want to insert the link, or select some text.
2. Hit / to open the inline palette and choose Link, click the **Link** button in the context menu, or hit **⌘ + K**.
3. Paste or type `mailto:something@address.com`, replacing `something@address.com` with the email address you would like to use.
4. Hit `Enter`.

### Representation in Markdown

```markdown
[This is a relative link to another page in this section](../content-structure/page.md)
[This is an absolute link](https://www.gitbook.com/blog)
[This is a link](mailto:support@gitbook.com) to our support email address
```

They render as follows:

[This is a relative link to another page in this section](../content-structure/)\
[This is an absolute link](https://www.gitbook.com/blog)\
[This is a link](mailto:support@gitbook.com) to our support email address

## Math & TeX

Using this option, you can create inline math formulas in your content. We use the [KaTeX](https://katex.org/docs/supported.html) library to render formulas.

{% hint style="info" %}
You can also insert a block-level math formula by opening the command palette in an empty block and choosing the second Math & TeX option.
{% endhint %}

### Representation in Markdown

```markdown
This is an inline formula: $$f(x) = x * e^{2 pi i \xi x}$$
```

It renders as follows: This is an inline formula: $$f(x) = x * e^{2 pi i \xi x}$$

## Buttons

Buttons are a great way to highlight calls to action or add a search or Ask AI bar to your docs. You can use them to send readers somewhere, or help them find answers.

### Button actions

Buttons can do more than link to a URL. Choose what a button does with its **On click** setting:

* **Open URL** — open a page, space, or external URL.
* **Open search** — run a search query, or show a search input.
* **Ask AI** — ask a question to the Assistant or AI Search. Add an optional preset question, or leave it blank to show an empty question input.
* **Select content** — show page content matching a slug. Choose an available slug or enter your own value.

These actions work on published pages, too — as you can see from the examples below.

#### **Add a link button**

Send readers to another page or an external URL:<a href="../../ai-for-your-readers/gitbook-ai-assistant.md" class="button primary" data-icon="gitbook-assistant">Learn more about Assistant</a>

#### **Add a search bar**

Open search with an optional preset query: <button type="button" class="button primary" data-action="search" data-icon="magnifying-glass">Search...</button>

#### **Add an AI Assistant bar**

Ask the Assistant with an optional preset question: <button type="button" class="button primary" data-action="ask" data-icon="gitbook-assistant">Ask a question...</button>

#### **Add a disabled button**

Show a button that’s intentionally inactive:<a class="button primary">Inactive button</a>

### Create and configure a button

1. Type `/` and choose **Button**.
2. Click the button to open the **Edit button** menu.
3. In **Icon and label**, enter the button's label and optionally choose an icon.
4. Under **On click**, choose an action, then add its value — for example a URL, a search query, or a preset question.
5. Choose a **Variant** and a **Size**.

**Variant** uses your site's customization, with **Primary** and **Secondary** styles. **Size** sets how large the button is on your published site. Search and Ask AI inputs support **Medium** and **Large**.

### Styles

Link and inactive buttons have both **Primary** and **Secondary** variants. Here are a couple of examples:

<a href="https://app.gitbook.com/join" class="button primary">Sign up to GitBook</a> <a href="inline.md#annotations" class="button secondary">Go to top</a>

### Representation in Markdown

```markdown
<a href="https://app.gitbook.com" class="button primary">GitBook</a>
```

It renders as follows: <a href="https://app.gitbook.com" class="button primary">GitBook</a>

## Icons

Icons add visual context to paragraphs, cards, and other content. They use the visual style defined in your customization settings.

Use an `<i>` element with both forms of the icon name. The Font Awesome class and token must match:

```markdown
<i class="fa-rocket">:rocket:</i>
```

Choose an icon name from the [Font Awesome icon picker](https://fontawesome.com/search). Unsupported names might not render or survive Git Sync.

<i class="fa-facebook">:facebook:</i> <i class="fa-github">:github:</i> <i class="fa-x-twitter">:x-twitter:</i> <i class="fa-instagram">:instagram:</i>

### Representation in Markdown

```markdown
<i class="fa-github">:github:</i>
```

It renders as follows: <i class="fa-github">:github:</i>

## Expressions

Expressions allow you to dynamically display content defined in a variable. Expressions can be inserted from the `/` menu. Once inserted, clicking on the expression will bring up the expression editor, allowing you to reference and [conditionally format](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Conditional_operator) your variable.

### Representation in Markdown

```markdown
Welcome to <code class="expression">page.vars.inlineExampleProduct</code>.
```

It renders as follows: Welcome to <code class="expression">page.vars.inlineExampleProduct</code>.

[^1]: This is an annotation.
