# Review rules

These are the rules the AI reviewer applies to docs pull requests. Edit this file to change what it looks for. Each rule has an id that findings use. Keep rules short and concrete: the model follows examples better than principles.

The reviewer only comments on lines a pull request adds or changes. It never comments on wording, spelling or punctuation. That's the job of a linter.

## duplicate

Site-wide context. Each fact has one home on the site.

- Before a change adds a sentence, section or page, check whether the same information already exists on another page in any of the five folders: `documentation`, `developers`, `guides`, `changelog` and `policies`.
- Flag added content that repeats what another page already explains, such as the same steps, the same explanation of a feature, or the same table of options.
- Suggest editing the existing page, or linking to it, instead of repeating it. Name the existing page in the evidence.
- A short sentence that introduces a topic and links to its home page is fine. So is a summary on an overview page that links to the details.
- Reusable content (`{% include %}`) is the exception: the same block can appear on many pages. When the same text has to appear in several places, suggest a reusable content block.
- Changelog entries that mention a feature aren't duplicates of the feature's page.

## block-choice

Use the GitBook block that fits the content, and no block when plain text works better. The published docs use `<details>` with a `<summary>` for expandable content. That's correct, don't flag it.

1. **Stepper**: only for a sequence of substantial steps, where steps contain several sentences, images or code. When every step is one line, a numbered list is better.
2. **Tabs**: only for parallel alternatives the reader picks between, such as languages, platforms or plans. Not for sequential content, and not with a single tab.
3. **Hints**: for information the reader must not miss (`warning`, `danger`) or a short aside (`info`, `success`). Not for content that belongs in the main text, not for a whole procedure, and not several in a row. The style should match: `danger` for data loss or security, `warning` for something that can go wrong.
4. **Expandable** (`<details>`): for optional detail, such as troubleshooting or a long example. Don't hide required steps in one.
5. **Tables**: for comparing items across several attributes. Not for a one-column list or for prose.
6. **Code blocks**: for code, commands, configuration and API payloads. Not for UI labels or prose. Use inline code for short names.
7. **Cards**: for navigating to other pages. Not for content that should be read on the page.
8. **Columns**: for a short text beside an image or code sample. Not for long text or more than two columns.
9. **Embeds**: a video or interactive resource should be an embed block, not a bare link on its own line.
10. **Other syntax**: Markdown or another docs platform's syntax standing in for a GitBook block. Examples: a bold "Note:" label instead of a hint, GitHub alerts (`> [!NOTE]`), `:::` admonitions, or components such as `<Tabs>`, `<Steps>` and `<Callout>`.

## lean

The change adds only what the reader needs.

- The diff is no larger than the fix needs. Flag added paragraphs that don't serve the change.
- No intro that restates the page title or heading, such as "This page explains how to…" or "In this section, you'll learn…".
- No recap or summary at the end of a page or section that repeats what was said.
- No hint, table, list or FAQ entry that adds nothing the text doesn't already say.
- No repetition within the page.

## faq

- An FAQ answer is one or two sentences, plus a link to the page that has the details.
- Flag FAQ answers that repeat a procedure, list steps, or copy content from another page.

## doc-type

Content belongs in the folder that matches its type:

- `documentation`: product docs. What a feature does and how to use it. Task-focused, no narrative.
- `developers`: API, SDK, CLI and integration docs for developers.
- `guides`: tutorials and use-case walkthroughs that combine features toward a goal.
- `changelog`: release notes. Managed by the release notes process.
- `policies`: legal and policy text.

Flag added content that belongs in another type, for example a release announcement ("We're excited to launch…", "New in December") on a product page, or a long tutorial narrative in `documentation`.

## changelog

Any change under `changelog/` is flagged by the script, not the model, because the changelog is managed by the release notes process.
