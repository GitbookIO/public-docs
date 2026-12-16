# Style guide

Generated from the Google developer documentation style guide and updated from the GitBook Docs Style Guide. Everything here is yours to edit. Rules carried over from Google's guide are marked with their original IDs; GitBook additions start at G-26. Anything still marked **Needs your input** is unfinished.

**How the AI uses this page:** GitBook's AI editor and agent read this page, and only this page, when writing, editing, and reviewing our documentation. Pages elsewhere in this space are for people; the AI never reads them, so every rule we want enforced must appear here. Our edits always win: change a rule here and the AI follows our version; delete a rule and the AI stops enforcing it.

**About the rule IDs:** Numbered rules (like G-10) are the enforceable tier. The AI flags violations directly and cites the ID, so any flag traces back to the exact rule that produced it. Unnumbered guidance, like the voice description, is judgment territory: the AI applies it when writing and offers it as suggestions for human review, but never flags it as a violation. To add an enforceable rule, give it the next number after the current highest (currently G-54), wherever on the page it lives. Never renumber or reuse an ID, because past flags and the decision log refer to them. Over time, numbers won't match page order. That's normal; an ID's only job is to stay stable.

This page reflects the Google developer documentation style guide (developers.google.com/style) as of **September 10, 2026**, and the GitBook Docs Style Guide. GitBook reviews and updates base templates when the source guides change.

> **Needs your input:** Confirm the Google snapshot date above against the revision date shown on developers.google.com/style.

### Introduction

This style guide defines the writing standards for all GitBook documentation: product docs, API references, tutorials, in-product copy, and release notes. It uses the Google developer documentation style guide as its base, with a small number of deliberate GitBook exceptions recorded in the decision log. Its goal is to keep our documentation clear, accurate, and consistent, no matter who writes it, humans or AI.

Our documentation exists to educate, inspire, and empower the people who use GitBook. It should help readers understand how GitBook works and how to use it well, show them what's possible, and give them the confidence to do more. Every page should be clear (easy for its intended audience to understand), useful (it answers what the reader wants to know or do, not what we want to say), and appropriate (its voice and level of detail match the context).

Before writing a page, write one sentence describing what it needs to do, framed as the reader's question. For example: _How do I set up a custom domain?_ When you're done, check that the page answers it and cut anything that doesn't.

### Audience and scope

**Who reads our documentation:** People who build and maintain documentation with GitBook. Many are developers with deep technical knowledge; many aren't. Readers are spread across the world and a large share read English as a second language. We assume general technical literacy but not familiarity with GitBook's concepts, so we explain ours fully and don't explain theirs. Plain, clear English is always the right call.

**Who writes our documentation:** GitBook's technical writing team, engineers documenting APIs and integrations, product and design teams writing in-product copy and release notes, and AI agents that draft, edit, and review content.

**What this guide covers:** Product documentation on docs.gitbook.com, API and developer references, tutorials and guides, in-product UI copy, error messages, and release notes. It does not cover marketing copy, blog posts, emails, or social content, which follow the Content Style Guide owned by the Marketing team.

#### About our Google base

Writers can consult the [Google developer documentation style guide](https://developers.google.com/style) for questions this page doesn't answer. For spelling, use Merriam-Webster. For non-technical style questions, use The Chicago Manual of Style, 17th edition. The AI enforces only what's written on this page. It doesn't consult Google's guide or apply rules from it that aren't recorded here. If a Google rule matters to us, it lives on this page. When we decide to differ from Google style, we change the rule here and record why in the decision log.

### Voice and tone

We write as a **knowledge-sharing expert**: technically credible, direct, and helpful. Not a boss, not a lecturer. More like a knowledgeable colleague who wants to help you do better work. Our voice is straightforward, approachable, technical, friendly, and trustworthy, and it doesn't change. Our tone adapts to context: a tutorial sounds different from an error message, but both use the same voice.

Three pillars describe the voice. **Friendly and trustworthy:** start from what the reader wants to know, be a confident guide rather than a passive observer, and don't be afraid to offer direction. **Straightforward and helpful:** get to the point, break complex things into steps, be honest when something isn't available yet, and don't pad. **Technical and inclusive:** calibrate technical depth to the reader, and write plain English for a global audience.

No slang, no pop-culture references, no forced humor, no hype, no idioms or culturally specific references. Prefer direct language over euphemism, and avoid phrases that don't translate well ("thanks for your message", not "thanks for reaching out").

This voice description is guidance, not flags: the AI writes and edits with it, and raises it only as suggestions for a human to weigh.

**Direct, not stiff** ✅ "If the request fails, check your API key first." ❌ "In the event that the request should fail, it is advisable to verify the API key."

**Professional, not chatty** ✅ "This query returns the last 30 days of results." ❌ "Ready for some query magic? This bad boy grabs a whole month of results!"

**Confident, not hyped** ✅ "The batch endpoint processes up to 10,000 records per call." ❌ "Our blazingly fast batch endpoint effortlessly crunches a massive 10,000 records!"

#### Tone by context

| Context              | Tone                                                           |
| -------------------- | -------------------------------------------------------------- |
| Tutorial / how-to    | Encouraging, step-by-step. Warm.                               |
| Conceptual docs      | Clear, informative. Build understanding without being dry.     |
| Reference docs / API | Precise and concise. Facts and parameters only.                |
| Error messages       | Empathetic and actionable. Say what happened, then what to do. |
| Release notes        | Crisp and factual, with personality. Headlines can have flair. |
| In-product UI copy   | Ultra-concise, consistent with UI capitalization rules.        |

#### The enforceable rules of voice

**G-1:** No exclamation points in body text. Exception: a single exclamation point is acceptable in short in-product success messages ("Your site is live!"). Never in procedures, reference content, or release notes.

**G-2:** Contractions are fine and encouraged (it's, don't, you're, we've). Avoid stacked, three-word, or non-standard contractions (shouldn't've, mightn't, guides're). Skip contractions only in warnings about destructive actions, where absolute clarity matters.

**G-3:** Don't use "please" in instructions. ✅ "Click **Save**." ❌ "Please click **Save**."

**G-26:** Address the reader as "you" and refer to GitBook as "we". Never mix "you" and "we" as subjects in the same sentence. ✅ "We recommend enabling Git Sync. You can turn it on in **Settings**." ❌ "We recommend you enable Git Sync, which you can do in **Settings**."

**G-27:** Don't call readers "users" in external content. Use "you", a specific role (developer, admin, editor), or "customers" as a last resort. "User" is acceptable when the sentence is about the reader's own end users: "Your site visitors see the published version."

**G-28:** Choose modal verbs precisely. Use "must" for requirements, "can" for capability or options, and "might" or "may" for uncertain outcomes. Don't use "should" in instructions: use "must" if it's required, or "We recommend…" if it's advisory. ✅ "You must add a payment method before publishing." ❌ "You should add a payment method before publishing."

### Word list

Terms inherited from the Google guide (**G-4**). Delete any row you disagree with, and log the change in the decision log so it sticks.

| Term                                      | Use                                           | Don't use               | Notes                             |
| ----------------------------------------- | --------------------------------------------- | ----------------------- | --------------------------------- |
| login (noun, adjective), log in (verb)    | "the login page" / "log in to your account"   | "login to your account" |                                   |
| email                                     | email                                         | e-mail                  |                                   |
| internet                                  | internet                                      | Internet                | Lowercase                         |
| open source                               | open source                                   | open-source             | Unhyphenated even as an adjective |
| sign-in (noun, adjective), sign in (verb) | "the sign-in flow" / "sign in to the console" | "signin"                |                                   |
| website                                   | website                                       | web site                |                                   |

**G-5:** Banned filler that presumes ease or pads the sentence: "simply", "easily", "just" (as a minimizer), "obviously", "of course", "quick" (as reassurance), "feel free to", "don't hesitate to". ✅ "Run the installer." ❌ "Simply run the installer." Exception: "just" meaning "only" or "recently" is fine ("returns just the first match").

**G-6:** Avoid time-anchored words that go stale: "currently", "at present", "at this time", "as of this writing", "new", "now" (as in "is now available"). State the fact without the anchor. Documentation should read as true whenever it's read.

**G-7:** "Click" a button or link, not "click on". ✅ "Click **Save**." ❌ "Click on **Save**."

**G-29:** Don't write "Note that…" in prose. Use a callout block, or rephrase the sentence so the information stands on its own.

**G-30:** Prefer plain words over formal ones.

| Instead of          | Use          |
| ------------------- | ------------ |
| require             | need         |
| ensure              | make sure    |
| provide             | give         |
| utilize             | use          |
| assist / assistance | help         |
| in order to         | to           |
| prior to            | before       |
| commence            | start        |
| terminate           | end, stop    |
| subsequent          | next         |
| elaborate           | tell us more |
| request (verb)      | ask          |

**G-31:** GitBook product names and terminology. Use names exactly as they appear in the product, with the capitalization shown.

| Term                    | Use                     | Don't use                         | Notes                                                                |
| ----------------------- | ----------------------- | --------------------------------- | -------------------------------------------------------------------- |
| GitBook                 | GitBook                 | Gitbook, gitbook, Git Book        | Capital G and B in prose.                                            |
| GitBook Agent           | GitBook Agent           | GitBook AI, Lens, the AI          | Our AI writing and review feature. Always capitalized.               |
| AI Assistant            | AI Assistant            | Ask AI, the AI                    | Our reader-facing documentation question-answering feature.          |
| AI Insights             | AI Insights             | insights, AI analytics            | Shows visitor questions and documentation gaps.                      |
| MCP for your docs       | MCP for your docs       | docs MCP, GitBook MCP             | Exposes published documentation through an MCP server.               |
| Git Sync                | Git Sync                | GitSync, git sync, Git sync       | Two words, both capitalized.                                         |
| space                   | space                   | Space                             | Lowercase. A documentation space.                                    |
| collection              | collection              | Collection                        | Lowercase. A group of spaces.                                        |
| variant                 | variant                 | Variant                           | Lowercase. A branch of a space for different audiences.              |
| section                 | section                 | Section                           | Lowercase. A container within a docs site.                           |
| page                    | page                    | Page                              | Lowercase. A document within a section.                              |
| page group              | page group              | Page Group                        | Lowercase. A navigation container for pages.                         |
| table of contents (TOC) | table of contents (TOC) | Table of Contents, TOC            | Spell out on first use, then use TOC.                                |
| block                   | block                   | Block                             | Lowercase. An editable unit within a page.                           |
| change request          | change request          | Change Request, pull request, PR  | Lowercase. GitBook's equivalent of a pull request.                   |
| live edits              | live edits              | Live Edits                        | Lowercase. Edits that don't need a change request.                   |
| locked live edits       | locked live edits       | Locked Live Edits                 | Lowercase. Edits that need a change request.                         |
| comment                 | comment                 | Comment                           | Lowercase. Feedback anchored to content.                             |
| discussion              | discussion              | Discussion                        | Lowercase. A threaded conversation about documentation.              |
| integration             | integration             | Integration                       | Lowercase. A connection to another service.                          |
| audience settings       | audience settings       | Audience Settings                 | Lowercase. Controls access to a published docs site.                 |
| custom domain           | custom domain           | Custom Domain                     | Lowercase. A domain connected to a published docs site.              |
| style guide             | style guide             | Style Guide                       | Lowercase. Rules GitBook Agent uses for writing and reviews.         |
| inline palette          | inline palette          | slash menu, command palette       | Lowercase. The / command menu.                                       |
| Markdown pages          | Markdown pages          | markdown pages                    | Capitalize Markdown. AI-ready exports with the `.md` file extension. |
| llms.txt                | llms.txt                | LLMs.txt, llms.txt file           | Lowercase filename. An AI-ready documentation index.                 |
| llms-full.txt           | llms-full.txt           | LLMs-full.txt, llms-full.txt file | Lowercase filename. Full AI-ready documentation output.              |
| docs site               | docs site               | documentation site, doc site      | Lowercase.                                                           |

> **Needs your input:** Add any other product names and features the team debates (for example, block names, plan names, integration names).

### Grammar and mechanics

| ID   | Rule                                                                           | Example                                                                                             | Notes                                                                                                                                                                                                           |
| ---- | ------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| G-8  | Address the reader as "you"                                                    | ✅ "You can share the file with your team." ❌ "The user should click Save."                          | See G-26 for "we" and G-27 for "users".                                                                                                                                                                         |
| G-9  | Use present tense                                                              | ✅ "Clicking **Publish** makes your space live." ❌ "Clicking **Publish** will make your space live." | Future tense only for actions that happen asynchronously after a trigger, or for genuinely future events ("Support for v1 ends in March").                                                                      |
| G-10 | Use active voice                                                               | ✅ "GitBook syncs your repo automatically." ❌ "Your repo is synced automatically by GitBook."        | Passive is fine when the actor is unknown or irrelevant ("The token is encrypted at rest") or to avoid blaming the reader. Test: add "by monkeys" to the end of the sentence. If it still parses, it's passive. |
| G-11 | Use the serial comma in every list of three or more                            | ✅ "spaces, collections, and variants" ❌ "spaces, collections and variants"                          | No exceptions.                                                                                                                                                                                                  |
| G-12 | Spell out zero through nine; numerals for 10 and above                         | ✅ "five workspaces", "24 integrations" ❌ "5 workspaces"                                             | Numerals always for versions, measurements, money, percentages, times, dates, step references, keyboard keys, and technical values. Use commas in numbers over 999 (1,000; 50,000).                             |
| G-13 | Em dashes take a space on each side                                            | ✅ "The API — which is public — returns JSON." ❌ "The API—which is public—returns JSON."             | GitBook standard; differs from Google. Use an em dash only when it's the best punctuation for the sentence.                                                                                                     |
| G-32 | Use curly (smart) quotes and apostrophes in prose; straight quotes inside code | ✅ She said, “This is the best tool for our team.” ✅ `visibility: "public"`                          | GitBook standard; differs from Google. Double quotes for quotations; single quotes for a word or phrase highlighted conceptually. No scare quotes.                                                              |
| G-33 | Don't use semicolons in prose                                                  | ✅ "Click the icon. It's in the top-right corner." ❌ "Click the icon; it's in the top-right corner." | Acceptable only to separate list items that already contain commas.                                                                                                                                             |
| G-34 | Put conditions before instructions                                             | ✅ "If you're on a Pro plan, enable…" ❌ "Enable… if you're on a Pro plan."                           |                                                                                                                                                                                                                 |
| G-35 | Use American English spelling, with Merriam-Webster as the reference           | ✅ "color", "behavior", "customization" ❌ "colour", "behaviour", "customisation"                     |                                                                                                                                                                                                                 |
| G-36 | Use "and" in body text, not an ampersand                                       | ✅ "spaces and collections" ❌ "spaces & collections"                                                 | Ampersands only in proper names, acronyms, and UI labels.                                                                                                                                                       |
| G-37 | En dashes for number and date ranges                                           | ✅ "7–14 days", "January 8–14", "January 24 – February 4"                                            | No spaces within a single month; spaces on both sides when the range crosses months.                                                                                                                            |
| G-38 | Hyphenate compound modifiers before a noun; don't hyphenate adverb + adjective | ✅ "step-by-step guide", "real-time sync" ❌ "fully-integrated"                                       | Hyphenate to avoid ambiguity ("re-sign" vs "resign").                                                                                                                                                           |
| G-39 | Ellipses only in UI menu items and to mark omitted words in quotations         | ✅ "Export…" (menu item), "\[…]" in a quote ❌ "And then… magic happens."                             | Never to trail off in prose.                                                                                                                                                                                    |

#### Numbers, dates, and special elements

**G-40:** Write dates and times in a universally readable format.

| Element                       | Format            | Example                 |
| ----------------------------- | ----------------- | ----------------------- |
| Specific date                 | Month D, YYYY     | March 17, 2026          |
| Date range (same month)       | Month D–D         | January 8–14            |
| Date range (different months) | Month D – Month D | January 24 – February 4 |
| Time                          | 24-hour           | 14:30                   |

**G-41:** Money: currency symbol before the amount, and state the currency and tax basis where relevant. GitBook bills in USD. ✅ "$19.99/month (USD, before tax)". Percentages use the % symbol; if spelled out, "percent", not "per cent".

**G-42:** Spell out an abbreviation on first use with the abbreviation in parentheses, then use the abbreviation. ✅ "Single sign-on (SSO)" then "SSO". No introduction needed for API, AI, HTML, CSS, HTTP, SSO, URL, JSON, CET.

**G-43:** File extension types are uppercase with a lowercase "s" to pluralize; specific filenames are lowercase in inline code. ✅ "a JPG file", "three PDFs", `styleguide.md`.

**G-44:** Keyboard shortcuts use the built-in keyboard formatting with + between keys. Spell out modifier names rather than Mac symbols. ✅ `Ctrl` + `Shift` + `P`. In plain-text environments, bold the whole sequence: **Ctrl + Shift + P**.

### Formatting

| ID   | Element          | Rule                                                                                                                                                                                                      | Example                                                                                                                     |
| ---- | ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| G-14 | Headings         | Sentence case, always. Capitalize only the first word and proper nouns.                                                                                                                                   | ✅ "Setting up your custom domain" ❌ "Setting Up Your Custom Domain". Product names keep their casing: "How Git Sync works". |
| G-15 | UI elements      | Bold UI element names the reader clicks, selects, or navigates to, with the product's exact casing. Never bold for general emphasis.                                                                      | ✅ Click **Publish** to make your space live.                                                                                |
| G-16 | Links            | Descriptive link text embedded in prose; never "click here", "this page", or a bare URL. When you must show a URL, omit http://www.                                                                       | ✅ Find out more on the \[Pricing page]. ❌ Find out more at https://www.gitbook.com/pricing.                                 |
| G-17 | Lead-ins         | Introduce every list and code block with a complete sentence ending in a colon, not a fragment completed by the items.                                                                                    | ✅ "GitBook supports three export formats:" ❌ "GitBook supports:"                                                            |
| G-45 | Page titles      | Gerund for task pages; noun phrase for conceptual and reference pages. Test: if the page answers "how do I…", use a gerund. If it answers "what is…" or "how does… work", use a noun phrase.              | ✅ "Setting up Git Sync" (task), "Git Sync overview" (concept), "API reference" (reference)                                  |
| G-46 | Heading levels   | One H1 per page (the title). H2 for major sections, H3 for subsections. Don't skip levels.                                                                                                                |                                                                                                                             |
| G-47 | Navigation paths | Bold each step and separate with →                                                                                                                                                                        | ✅ Go to **Settings → Integrations → Git Sync**.                                                                             |
| G-48 | Inline code      | Use for commands, file paths, environment variables, parameter names and values, API endpoints, and any string the reader types or copies verbatim. Never apply bold and inline code to the same element. | ✅ Run `gitbook build`. ✅ Set `visibility` to `public`. ✅ `GET /v1/spaces/{spaceId}`                                         |
| G-49 | Code blocks      | Always include a language tag. Always use straight quotes inside code blocks. Code samples should be complete and runnable where possible.                                                                | A fenced block tagged `bash` containing `gitbook build --output ./dist`                                                     |
| G-50 | Emphasis         | Italics only for titles of works and a word used as a word. Never underline (reserved for links). Don't use bold, italic, caps, or underline for general emphasis, and don't combine them.                | ✅ The key word here is _intentional_.                                                                                       |

Additional formatting guidance (not flagged): Use tables for structured reference data with two or more attributes per item, always with a header row, never for simple lists. Use numbered lists only for sequential steps and bullets for everything else; never use a list for a single item; keep items grammatically parallel; and when items follow a colon lead-in, start each with a capital and end with a period.

### Writing procedures

**G-18:** Number sequential steps. Use a single bullet, not "1.", for a one-step procedure.

**G-19:** State the location or goal before the action. ✅ "In **Settings**, click **Integrations**." ❌ "Click **Integrations** in **Settings**."

**G-20:** One action per step. Combine only when actions are trivially linked ("Click **Save**, and then click **OK**" is acceptable as one step).

**G-21:** Write steps in the imperative, leading with the verb. ✅ "Open the file." ❌ "You should now open the file."

Example of a well-structured procedure:

1. In your space, go to **Settings → Customization**.
2. Under **Theme**, select a color scheme.
3. Click **Save** to apply your changes.
4. If you're using a custom domain, republish your site for the changes to take effect.

### Content types and templates

We organize documentation along Diátaxis lines: tutorials and how-tos help readers do something, conceptual pages help them understand something, and reference pages give them facts to look up. Match the page's tone (see the tone table above), title form (G-45), and structure to its type.

| Content type       | Use it for                                                      | Template or example                                                                                                                                                                                                                  |
| ------------------ | --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Tutorial / how-to  | Step-by-step tasks with a clear outcome.                        | Gerund title. Short intro stating the goal and any prerequisites. Numbered steps following G-18 to G-21. End with what the reader sees when it worked and where to go next.                                                          |
| Conceptual         | Explaining what something is or how it works, not how to do it. | Noun-phrase title. Lead with the reader's question or the problem being solved. Build from simple to complex. Link to related procedures.                                                                                            |
| Reference / API    | Endpoints, parameters, configuration options, supported values. | Noun-phrase title. Every endpoint needs a one-line description, required and optional parameters with types, a request example, and a response example. Present tense: "Returns a list of spaces." Mark required parameters clearly. |
| Release notes      | Announcing shipped changes.                                     | Crisp and factual, headline can have flair. What changed, who it affects, what to do (if anything). Link to the docs page for the feature.                                                                                           |
| In-product UI copy | Buttons, labels, tooltips, empty states.                        | Ultra-concise. Match the product's capitalization rules. Follow G-1's success-message exception.                                                                                                                                     |
| Error messages     | Telling the reader what went wrong.                             | Say what happened, then what to do. See G-52.                                                                                                                                                                                        |

> **Needs your input:** Link each row to a template page or a canonical example page in the docs once you have them.

#### Code samples and placeholders

**G-51:** Use obviously fake placeholder values in code samples and examples: `YOUR_API_TOKEN`, `<space-id>`, `example.com`. Never include real API keys, real email addresses, or real customer data. Add inline comments to explain non-obvious lines.

#### Error messages

**G-52:** Tell the reader what happened, then what to do. Don't blame the reader, don't be vague, and never show a bare error code without a plain-language explanation.

| ✅ Do                                                                  | ❌ Don't                                 |
| --------------------------------------------------------------------- | --------------------------------------- |
| Your API token has expired. Generate a new one in **Settings → API**. | Error 401: Unauthorized.                |
| We couldn't find that space. Check the space ID and try again.        | Something went wrong. Please try again. |

#### Callouts

Guidance, not flagged: use callouts purposefully. Overuse dilutes them.

| Type        | When to use                                                        |
| ----------- | ------------------------------------------------------------------ |
| Info / Note | Supplementary information useful but not essential to the task     |
| Tip         | A better way to do something; a shortcut or best practice          |
| Warning     | Action that could cause data loss, errors, or irreversible changes |
| Danger      | Critical: could cause service disruption or permanent data loss    |

### Accessible writing

**G-22:** Write descriptive alt text for every meaningful image. Describe what the image shows, not what the file is called. Use empty alt text for purely decorative images. ✅ "The GitBook editor showing the inline palette open on a blank page" ❌ "Screenshot" or "image.png"

**G-23:** Don't rely on color, position, or direction alone to convey meaning. Avoid "the green button", "the panel on the right", "see above", and "see below". Name the element instead, and link to a section rather than pointing at it. If you must refer to page order, prefer "earlier" and "later".

**G-53:** Don't use screenshots as a substitute for written instructions. Include both.

**G-54:** Use CamelCase in hashtags so screen readers parse them: #GitBookStories, not #gitbookstories.

G-16 applies here too: link text describes the destination and makes sense out of context.

### Inclusive language

**G-24:** Use gender-neutral language. Use singular "they" when gender is unknown or irrelevant; never "he or she". Don't refer to groups as "guys" or to adult women as "girls". Avoid referring to a person's gender or sexuality in technical content.

| Instead of                    | Use                           |
| ----------------------------- | ----------------------------- |
| guys (for a group)            | folks, everyone, the team     |
| girls / females (for adults)  | women                         |
| he or she                     | they                          |
| businessman                   | businessperson                |
| manpower                      | workforce, staffing, capacity |
| disabled people, the disabled | people with disabilities      |
| normal (for typical users)    | typical                       |
| minorities                    | underrepresented groups       |

**G-25:** Replace ableist, violent, and exclusionary technical idioms.

| Instead of            | Use                                                          |
| --------------------- | ------------------------------------------------------------ |
| sanity check          | confirmation check, quick check                              |
| kill the process      | stop the process (the literal `kill` command keeps its name) |
| master (branch)       | main                                                         |
| whitelist / blacklist | allowlist / denylist                                         |
| master / slave        | primary / replica, leader / follower                         |
| dummy value           | placeholder value, example value                             |

For a fuller list, refer to the [Inclusive Naming Initiative](https://inclusivenaming.org/).

### Ownership and updates

> **Needs your input:** Confirm the owner.

**Owner:** \[Owner name], GitBook documentation team.

**Review cadence:** Quarterly, plus an immediate review whenever GitBook updates the base template from a new Google guide revision or a product name changes.

**How to propose a change:** Open a change request on this page with the edit and a one-line rationale. If it changes what the AI enforces, add a row to the decision log in the same change request. The owner reviews and merges. For quick questions, ask in the docs channel in Slack.

**When settled decisions can be revisited:** A logged decision stays settled until the next quarterly review unless the Google guide changes on that point, a product rename makes it wrong, or the AI produces a pattern of false flags traced to that rule. Reopening a decision means adding a new decision log row, not editing the old one.

### Decision log

Record every deliberate departure from Google style here, alongside other settled decisions, so debates don't reopen. Changing a rule above changes what the AI enforces; this log remembers why.

| Date       | Decision                                                                                                       | Differs from Google? | Rationale                                                                                                                                                                          |
| ---------- | -------------------------------------------------------------------------------------------------------------- | -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2026-09-10 | Em dashes take a space on each side (G-13 rewritten).                                                          | Yes                  | Long-standing GitBook standard across all content. Matches how the product's own UI copy and marketing read.                                                                       |
| 2026-09-10 | Curly quotes and apostrophes in prose; straight quotes in code (G-32).                                         | Yes                  | Long-standing GitBook standard. Straight quotes in code keep samples copy-pasteable.                                                                                               |
| 2026-09-10 | Use "we" for GitBook as a company (G-26).                                                                      | Yes                  | Reinforces the knowledge-sharing expert persona. Google avoids first person; we use it deliberately.                                                                               |
| 2026-09-10 | Exclamation points banned in body text, with an exception for short in-product success messages (G-1 amended). | Partly               | Google bans them outright. The terminology page allowed occasional use in success and marketing contexts. Docs and release notes stay exclamation-free; UI success copy keeps one. |
| 2026-09-10 | Never call readers "users" in external content (G-27).                                                         | No (stricter)        | GitBook standard. "You", a role, or "customers" reads as more direct and human.                                                                                                    |
| 2026-09-10 | Don't use "should" in instructions; use "must" or "We recommend…" (G-28).                                      | No (stricter)        | Resolves ambiguity between requirement and advice. The older marketing guides used "should" freely; docs don't.                                                                    |
| 2026-09-10 | Serial comma always, in every list of three or more (G-11 kept as absolute).                                   | No                   | Resolves a conflict with the Writing Reference Guide, which allowed skipping it in short lists. Docs take the stricter rule.                                                       |
| 2026-09-10 | No semicolons in prose (G-33).                                                                                 | No (stricter)        | Resolves a conflict with the Writing Reference Guide, which allowed them for short in-sentence lists. Shorter sentences read better for a global audience.                         |
| 2026-09-10 | American English spelling, Merriam-Webster as reference (G-35).                                                | No                   | The Docs Style Guide had a few British spellings ("colour", "behaviour"); the Content Style Guide requires American. Standardize on American, which also matches Google.           |
| 2026-09-10 | The AI feature is "GitBook Agent", never "GitBook AI" or "Lens" (G-31).                                        | N/A                  | The older marketing guides used the earlier names. The terminology page is the source of truth.                                                                                    |
| 2026-09-10 | Lists and code blocks are introduced by a complete sentence, not a fragment (G-17 tightened).                  | Yes                  | Google allows a fragment. GitBook's guide requires a complete sentence so items don't depend on the lead-in to parse, which helps non-native readers.                              |
| 2026-09-10 | Ellipses banned for trailing off; allowed only in UI menu items and to mark omissions in quotations (G-39).    | No                   | The Writing Reference Guide allowed them "for emphasis or drama" in titles. That applies to marketing only; docs never trail off.                                                  |
| 2026-09-10 | Cross-month date ranges take spaces around the en dash; same-month ranges don't (G-37, G-40).                  | No                   | Resolves a conflict with the Writing Reference Guide, which spaced all ranges. Docs follow the Docs Style Guide table.                                                             |
