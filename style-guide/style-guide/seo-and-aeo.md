# SEO and AEO

Write documentation so people, search engines, and AI answer engines can find, understand, and use accurate information.

At the content level, search engine optimization (SEO) and answer engine optimization (AEO) rely on many of the same qualities: clear intent, descriptive titles and headings, direct answers, consistent terminology, useful links, and accurate information.

Prioritize clarity, explicitness, and useful structure. Improvements should also improve, or at minimum preserve, the experience for human readers. Don’t make documentation repetitive, unnatural, or less useful purely to influence search rankings or AI citations.

| Guidance                         | Do                                                                                                     | Don’t                                                                                 |
| -------------------------------- | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------- |
| Answer directly                  | ✅ Give the key answer before background or supporting detail.                                          | ❌ Make readers work through a long introduction before reaching the answer.           |
| Use specific titles and headings | ✅ “How to configure SSO”                                                                               | ❌ “Configuration”                                                                     |
| Make sections clear in isolation | ✅ State the subject and important relationships explicitly.                                            | ❌ Depend heavily on vague references such as “this,” “it,” or “as mentioned earlier.” |
| Use reader terminology naturally | ✅ Introduce “single sign-on (SSO)” when readers may search or ask about either term.                   | ❌ Repeat several variations of the same term purely to target searches.               |
| Keep sections focused            | ✅ Give setup, limitations, and troubleshooting separate sections when they answer different questions. | ❌ Combine unrelated topics into one long section.                                     |
| Preserve important context       | ✅ Keep limitations and conditions close to the claim they affect.                                      | ❌ Put a broad claim in one section and an important exception several sections later. |
| Be explicit about scope          | ✅ “On Enterprise plans, organization admins can…”                                                      | ❌ “Admins can…” when the behavior varies by plan.                                     |
| Link related information         | ✅ Link to the canonical prerequisite or related concept where it becomes relevant.                     | ❌ Add unnecessary links solely to influence search performance.                       |

The enforceable rules of search and answer optimization:

* **AEO-1: Put the direct answer first.** When a section answers a question, explains a concept, or resolves a task, state the key answer before supporting detail or background where possible. Include an essential qualification in the opening answer when omitting it would make the answer misleading.
* **AEO-2: Use descriptive headings.** Headings should identify the topic, question, or task covered in the section. Avoid vague headings such as “Overview,” “More information,” or “Other options” when a more specific heading would be clearer.
* **AEO-3: Make sections understandable with minimal surrounding context.** State important subjects and relationships explicitly instead of relying on vague references. Don’t repeat information solely to make every section completely standalone. ✅ “Deleting a site doesn’t delete its spaces.” ❌ “This doesn’t delete them.”
* **AEO-4: Use consistent terminology for the same concept.** Use the official name for products, features, settings, and concepts. Introduce a commonly used alternative term when it helps readers find or understand the content, but don’t switch between terms unnecessarily.
* **AEO-5: Define important concepts explicitly.** When introducing a term that readers may not know, provide a concise definition close to its first use.
* **AEO-6: Keep prerequisites, limitations, conditions, and exceptions with the claims they affect.** State important qualifications explicitly and place them in the same section as the relevant answer whenever possible. Don’t require readers to infer them from another part of the page.
* **AEO-7: State relationships between concepts explicitly.** Name what an action affects, doesn’t affect, requires, creates, or changes. ✅ “Archiving a space removes it from the site but doesn’t delete its content.” ❌ “Your content remains safe.”
* **AEO-8: Keep each section focused on one coherent topic or task.** Split content when a section contains distinct questions, behaviors, or tasks that readers may need independently. Don’t split closely related information purely to create more headings.
* **AEO-9: Preserve context in structured content.** Lists, tables, code examples, and callouts must include enough labels and context to remain understandable when read independently. Avoid values or labels whose meaning depends entirely on preceding prose.
* **AEO-10: Avoid unnecessary or conflicting duplication.** Prefer one authoritative explanation of a fact and link to it from related content. Repeat information only when the additional context is necessary for the reader to complete the task or understand the concept.
* **AEO-11: State the scope of conditional facts.** When behavior varies by plan, version, platform, role, environment, region, or configuration, state that scope with the claim. ✅ “In API v2, this endpoint returns…” ❌ “This endpoint returns…” when the behavior differs between versions.
* **AEO-12: Give every page a specific, descriptive title.** The page title must identify its primary topic, question, or task and distinguish it from related pages. Avoid generic titles such as “Overview,” “Introduction,” or “Configuration” when they don’t identify what the page covers.
* **AEO-13: Use a logical heading hierarchy.** Use H2 headings for the main sections of a page and H3 headings for subsections within them. Don’t skip heading levels or choose a heading level solely for its visual appearance.
* **AEO-14: Link required and related context to its canonical page.** When readers need a prerequisite, concept, procedure, or reference documented elsewhere, link to the authoritative page where it becomes relevant. Use descriptive link text and don’t add repeated or loosely related links solely for optimization.

When writing or reviewing documentation, use examples where they make complex or ambiguous concepts easier to understand. Concrete examples are particularly useful for configuration, permissions, API behavior, conditional logic, and other cases where an abstract explanation could be interpreted in more than one way.

Use terminology that reflects how readers search or ask about a topic when it improves clarity or discoverability. Introduce common alternatives alongside the official term where useful, such as “single sign-on (SSO),” but don’t repeat synonyms or keywords unnaturally.

Consider whether the page title, description, and opening accurately represent its primary intent. Don’t promise information in the title or description that the page doesn’t provide.

When several pages answer substantially the same question, suggest consolidating them or clarifying their individual audience, scope, or purpose. Avoid creating pages that compete with or contradict an existing authoritative answer.

Don’t add FAQ sections, question-style headings, summaries, keyword repetition, or other content solely for SEO or AEO. Use them when they genuinely improve the documentation for readers.

When reviewing documentation, suggest improvements when content is difficult to find, understand, or extract in isolation, even when it doesn’t violate a numbered rule. This can include buried answers, unclear relationships, ambiguous references, missing scope, weak titles, absent internal links, or passages that rely heavily on surrounding context.
