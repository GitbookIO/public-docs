---
keywords:
  - changelog
description: A full rundown of our latest releases, improvements and fixes in GitBook
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
tags:
  - changelog
---

# Product updates

{% updates format="full" %}
{% update date="2026-12-30" tags="new-releases,improvements,fixes" %}
## Keep tags internal

You can mark a [tag or category](../documentation/create-content/content-structure/page/tags.md) as internal to keep it out of your published docs. Your team can still see it in the app, but readers, site search, and AI Assistant can’t see it or anything nested below it.

Internal settings also sync through Git Sync and the change request content API.

## Catch visibility condition mistakes

GitBook checks [adaptive content](../documentation/publish/adaptive-content/adapting-your-content.md) conditions as you write, helping you avoid showing content to the wrong visitors. It highlights mistakes when you stop typing and offers a one-click fix. It also warns about impossible claim values, conditions that show content to visitors without claims, and claims your site doesn’t have.

GitBook and the API reject invalid conditions, including text used as a condition, such as `|| 'enterprise'`, comma-separated lists, and misspelled names. The visitor claims editor shows where each claim is used and asks for confirmation before changes or deletion affect who sees content.

Adaptive content is available on Ultimate and Sponsored sites.

### Improvements

This release includes the following improvements:

* GitHub Files connects through a dedicated GitHub App, with read-only access to selected repositories and tokens that expire within one hour. If you already use the integration, reconnect it to use the app.
* Set a space’s language to German (informal) to address readers with “du” instead of “Sie” in the published interface and AI Assistant.
* The [Insights](../documentation/analytics/insights/) Traffic report groups “Page not found” views into one row linking to the broken URLs report. Deleted pages show the URL visitors viewed.
* Verified email domains in organization SSO settings can include subdomains, covering addresses such as `name@team.example.com`.
* Installing GitBook in Claude from onboarding or Developer tools opens the verified GitBook plugin, including GitBook skills.
* The [OpenAPI specification](../documentation/create-content/openapi/) screen lists spec problems with links to their lines, shows your other specs, and lets you choose where to add the generated API reference.

### Fixes

This release includes the following fixes:

* Pasting content or pages with images no longer fails with a “File with same ID already exists” error.
* The editor no longer crashes when you keep one side of a merge conflict while its text is selected.
* Changing a nested page’s slug creates a redirect from its old URL again.
* Opening a deleted page’s comment from the Comments panel no longer shows an error.
* In change request diffs, changed tabs blocks open on the first changed tab. Highlights appear only on the tab you’re viewing.
* Conditional steps in stepper blocks survive conversion to and from Markdown.
* AI Assistant on large sites no longer rejects valid search results, so it can find answers in your docs.
* Email-link sign-in completes after two-step authentication. Email and password changes complete after you sign in again.
* When GitBook asks you to sign in again, it identifies the account to use instead of creating a second account.
* OpenAPI webhook payloads appear in Markdown pages and `llms-full.txt`. URL-linked specifications show when GitBook last checked the URL, and the spec viewer keeps syntax colors on long lines.
* When GitLab rejects a Git Sync push over the file size limit, Git Sync names the affected files and explains how to fix them. Language variants in the Git Sync content mapping show one icon.
* Site structure shows the correct URL for non-default variants of the default section. Site settings pages no longer show an empty header bar.
* Missing or inaccessible change request previews show a “not found” page instead of a server error.
* Visitors signing in or out with Auth0 on a share-link site with adaptive content stay on the shared link.
* Upgrading a site’s plan through checkout to use adaptive content turns it on when the upgrade completes.
* The billing API returns a `400` error instead of `500` for a plan that isn’t self-serve.
{% endupdate %}

{% update date="2026-12-23" tags="new-releases,improvements,fixes" %}
## Site customization, reorganized

[Site customization](../documentation/manage-your-site/customization/) is now organized into **General**, **Style**, **Navigation**, **Page features**, and **AI Assistant**. The settings sit in a panel beside a full-height preview, and you set each color for light and dark mode in one control.

The preview’s address bar shows who can visit the site, links to its audience settings, and opens the live site, including the latest share link for sites shared by link.

### Improvements

* In the Library, you can sort tags by name or by last update, see how many pages use each tag, and list those pages by pressing the count or by filtering pages by tag. Tags and categories can also have a note that tells your team when to use them. Notes are never published.
* Searching in the tag picker matches parent tag and category names.
* You can color the background of [table](../documentation/create-content/blocks/table.md) cells from the cell options menu.
* Page groups can start collapsed in the published table of contents (TOC), set from the group’s menu or with Git Sync. Git Sync also syncs a group’s collapsed, hidden, audience condition, and search indexing settings in `SUMMARY.md`.
* Press **Cmd + K** and type the name of a page, such as “Redirects”, “Audience”, or “Fonts”, to jump to it from anywhere in the app. The palette also has a lighter design.
* Switching pages, opening page menus, and filtering pages is faster in spaces with hundreds of pages.
* From **Account settings**, you can sign out of every device and revoke your API tokens and authorized apps.
* The sign-in screen marks the sign-in method you last used in this browser.
* When GitBook is down, published docs and the app show a clear “temporarily unavailable” message with a link to GitBook’s status page. When the app can’t reach GitBook, it shows troubleshooting links.
* Personal API tokens with IP restrictions work with GitBook MCP, checked against the address your MCP client connects from. The token dialog explains how this works, and a blocked request returns a clear 403 error instead of a sign-in prompt.
* The **MCP access** page explains what [MCP for your docs](../documentation/ai-for-your-readers/mcp-servers-for-published-docs.md) does for your readers’ AI tools, shows where readers find it, and adds one-click setup for Cursor and a command for Codex. A new **Show a connect button** setting adds a button to your published docs that helps readers connect their AI tools.
* Searching your docs through MCP matches both keywords and meaning, and its results show parent pages, section headings, and excerpts.
* When you open a page from site search on a published site, your search terms are highlighted in the page.
* Switching sections on a published site keeps the variant you selected whenever the other section has a variant with the same name.
* Updates blocks show their dates in the site’s language, and OpenAPI operation pages use the operation’s description as their meta description.
* In [Insights](../documentation/analytics/insights/), the Engagement report shows which entry point each AI Assistant question came from.
* The change requests list shows which change requests have no changes, and you can filter the list, and the API, by any attached link, such as a pull request or a GitHub, Linear, Jira, Slack, Notion, or Figma link.
* Reverting a change request to a version from before it was updated warns you that newer content will be removed, and explains how to keep it.
* The page edit dialog warns you when another page at the same level already uses the same slug.
* Site customization has a **Social** page where you choose the style of your site’s social images.
* The site **Audience** settings have a new design, with an editor for the visitor claims your site uses.
* The Insights cookie toggle is available on all plans.
* The organization switcher in the sidebar has a search field, so you can find any organization.
* Members you pick in the **Add team members** dialog stay selected when you search again or change page, so you can add several people to a [team](../documentation/collaborate/member-management/teams.md) at once.
* [Broken links](../documentation/analytics/broken-links.md) autopilot is split into separate **Inbound redirects** and **Outbound link fixes** settings, so you can set each one on its own.
* Before it drafts a change request for a content gap, GitBook Agent checks what your site already documents, and it puts the explanation on one main page instead of repeating it across pages, adding a short link from another page when needed.
* GitHub channels can skip automatic change requests for pull requests with labels you choose, and they read pull requests with up to 1,000 changed files.
* The site **Connections** page explains what connecting a source does and groups sources by what they bring. The **Channels** page explains what GitBook Agent does in each tool and walks you through connecting it, ending with example mentions to try.
* The Docs Embed settings page explains the embed and walks you through adding it with a script tag, the NPM package, or React.
* **Developer tools** shows how to install GitBook skills for AI agents.
* Git Sync signs the commits it makes with a new GNU Privacy Guard (GPG) key, `AEBC687EC8F7C35E`. If you verify GitBook’s commits, add the new key from [gitbook-bot’s public keys](https://github.com/gitbook-bot.gpg).
* [Enterprise audit logs](../documentation/account-and-billing/audit-logs/actions.md) record more events, including billing and plan changes, Git Sync setup, imports, and exports, and completed style guide checks.

### Fixes

* The editor no longer crashes with an image toolbar open, when a math formula changes as its block leaves the page, or when you press Backspace in a table with a stale row selection.
* Duplicating a page or clicking a collaborator’s avatar no longer shows an error, and **Cmd + Z** undoes adding a page cover and other cover changes.
* Links to other spaces and sections of the same site no longer show the external-link arrow in the editor or in the published TOC.
* Git Sync imports no longer fail with “Git object reader is closed” on very large reusable content or with “Out of date timestamp”, and spaces added to a Git Sync site as a new section, or duplicated, export to the repository.
* `.gitbook.yaml` redirects apply when the same commit removes the pages at those paths, and extensionless relative Markdown links resolve to a `.md` file when there’s no folder `README.md`. Git Sync asks you to reconnect GitHub when the GitBook app was uninstalled or suspended, instead of showing as active while syncs fail.
* The site revision diff shows what changed about a page group, and **Collapse all** and **Expand all** cover groups and link pages.
* Publicly shared change request previews work again on sites that turned them on, and on sites with authenticated access the GitHub “GitBook / Preview” check opens the preview in GitBook again.
* Clicking an “Auto-merge turned off” notification opens the change request instead of crashing, requesting a review from yourself no longer sends you an email, and the change request header no longer overlaps the view tabs on smaller screens.
* AI Assistant works again on published sites where it failed with “This content token can only read the live content of a space”, and files attached on share-link and visitor-authenticated sites open again instead of failing with a 502 error.
* Site search and indexing no longer fail on pages with certain special characters, pages with very large tables load again, and llms.txt and llms-full.txt no longer show outdated content from other spaces.
* On the Changes screen of a Git Sync pull request, OpenAPI blocks show the specification version from the pull request instead of “Operation not found”, and unresolved `$ref`s are reported where they’re written.
* Translated spaces no longer show “Not found” after a translation update, and a site’s **Overview** no longer shows “Not found” after an imported space is deleted.
* The customization preview no longer crashes after you edit header or footer links, color swatches in the site style stay visible against their background, and pressing Enter in the color picker applies the color.
* Creating a tag whose name already exists shows a clear error.
* A page with an invalid color style in its Markdown imports without failing, and Git Sync limits page titles from `SUMMARY.md` to 100 characters every time.
* Broken link checks no longer time out on sites with many open findings, and cleaning up old inbound drafts no longer deletes redirects someone edited or published.
* Published sites refresh an integration’s cached content when its development mode is turned on or off.
* The API returns a 409 error instead of 500 when you update a change request with merge conflicts, and a 400 error with format guidance for malformed `claims` in site previews.
* The app loader no longer appears in the top-left corner of the screen while the app opens.
{% endupdate %}

{% update date="2026-12-16" tags="new-releases,improvements,fixes" %}
## Auto-merge and revert change requests

When a check or merge rule is still blocking an open [change request](../documentation/collaborate/change-requests/), you can now turn on [auto-merge](../documentation/collaborate/change-requests/#turn-on-auto-merge). GitBook merges the change request once its merge rules pass and its discussions are resolved. The merge status panel and the header tooltip show what auto-merge is still waiting on.

You can also [revert a merged change request](../documentation/collaborate/change-requests/#revert-a-merged-change-request). GitBook opens a new draft change request that puts the changed pages back, so you can review the revert before it goes live.

## Service accounts and API token controls

Admins can now create [service accounts](../documentation/collaborate/member-management/api-access-and-service-accounts.md). Service accounts support both [API tokens](../developers/gitbook-api/authentication.md) and OAuth 2.0, and they’re available on Pro, Enterprise, and Community plans.

Admins can also block or allow personal API tokens for the whole organization and for each member.

## OpenAPI specifications from your site

You can now see and manage a site’s [OpenAPI](../documentation/create-content/openapi/) specifications, and your organization’s, from the site itself, in a single list. From a specification’s screen, you can preview the whole site with any version of that specification before you publish it.

The version selector shows each version’s `info.version`, specifications served as minified JSON open indented in the spec editor, and new API references use one page per operation by default.

### Improvements

* Site search now ranks guides above reference pages, so readers find the guide first. Searches about a release, such as “when was it released”, find your release notes, and naming a reference section keeps its pages in score order.
* On published sites, readers can filter search results by [section group](../documentation/create-content/content-structure/section-group.md), and searching a versioned section looks in the version they’re reading. Quoted phrases are highlighted in the results.
* Search through MCP and the API returns more of the sections that match, with the headings above each one, and shows the section of each page that best answers the question.
* A new [**Expand sub-pages**](../documentation/create-content/content-structure/page/#expand-sub-pages) page option shows a page’s sub-pages in the published table of contents by default. You can also set it with `expanded: true` in Git Sync frontmatter.
* You can set [page group](../documentation/create-content/content-structure/page/#page-groups) icons from Git Sync by putting an icon before the group title in `SUMMARY.md`.
* You can [move a variant to another section](../documentation/manage-your-site/site-structure/variants.md#moving-a-variant-to-another-section) by dragging it in the site structure, and the site structure warns you when a section or variant slug clashes with a top-level page in the home space.
* Variables and [reusable content](../documentation/create-content/reusable-content.md) are marked in the editor while you edit, so you can spot them without hovering. Reusable content blocks say “Editing reusable content” while you edit them in a page, so it’s clear your changes apply everywhere the content is used.
* In [tables](../documentation/create-content/blocks/table.md), typing `/` in an empty cell inserts a list or any other block the cell supports.
* You can [delete several images at once](../documentation/create-content/blocks/insert-files.md#deleting-a-file) from the Library.
* You can mark an [annotation](../documentation/create-content/formatting/inline.md#annotations) as a note to show it behind an info icon after its text, instead of underlining the text.
* The new **Show date** setting hides the dates in an [Updates](../documentation/create-content/blocks/updates.md) block.
* Editing a [page cover](../documentation/create-content/content-structure/page/#page-covers) happens in one **Cover options** menu, from the page header, the page actions menu, or the cover itself. A hidden cover comes back with **Add cover**.
* A **+** button beside **Pages** lets contributors [add a page](../documentation/create-content/content-structure/page/#create-a-new-page) in a new change request without clicking **Edit** first.
* You can make the [Ask button](../documentation/ai-for-your-readers/gitbook-ai-assistant.md#choose-your-sites-search-experience) stand out on your docs site with the prominent style under **Customization → AI → Appearance**. Sites that use a third-party assistant can do the same from the AI Assistant customization.
* A [site description](../documentation/manage-your-site/customization/icons-colors-and-themes.md#description) in site customization becomes the meta description of pages without their own and appears at the top of the site’s llms.txt. Very large sites now [split their llms.txt file](../documentation/getting-started/llm-ready-docs.md) into smaller files, so AI agents load less irrelevant content.
* In [Insights](../documentation/analytics/insights/), a No results card in the Search report ranks searches that found nothing by volume. The Traffic report counts unique visitors by any visitor attribute, such as their organization, and you can pick referrer, link, ad, and UTM values from a list when you filter.
* Site admins can [delete AI Assistant questions](../documentation/analytics/insights/ai-insights.md#questions) and their recorded answers from the AI Assistant dashboard, for example when a question contains sensitive data.
* [Site Members](../documentation/manage-your-site/site-permissions.md#where-to-manage-this) shows where a member’s space and collection access comes from, so you can find access differences.
* The [Broken links](../documentation/analytics/broken-links.md) screen shows how and when inbound broken links were resolved, with a **Resolved by** filter.
* GitHub channels set up as a Collaborator can open docs change requests automatically when a pull request is ready for review or merges, instead of waiting for a mention. It’s opt-in under **Settings → Channels → GitHub**, and it turns on once your GitHub App installation accepts pull request events.
* [Jira channels](../documentation/gitbook-agent/channels.md) write a short brief for each change request, using the issue’s discussion too. Follow-ups in a Jira or Linear thread revise the original change request instead of opening a new one.
* [Enterprise audit logs](../documentation/account-and-billing/audit-logs/actions.md) now record when change requests are created, updated, merged, or deleted, and when auto-merge is turned on or off. They also cover integration installations and connections, import cancellations, OpenAPI and manual site previews, style guide check requests, ads partner review outcomes, and more staff actions involving moderation, branding, integration routing, and custom domains.
* Change requests opened from site findings show in the Change Requests list by default. Merged change requests say they show pages as they were merged, and link to the current version of each page.
* The [Docs Embed](../documentation/publish/embedding/configuration/customizing-docs-embed.md#removing-the-background-gradient) keeps the language variant a reader picked across its tabs, and you can turn off its radial gradient background.
* On sites with a style guide, GitBook Agent’s change request review also checks the changes against the style guide and leaves its suggestions as comments. A new merge rule can require this check.
* Site admins with content gaps access can turn on [**Draft for review**](../documentation/analytics/content-gaps.md#drafting-change-requests-automatically) in Content gaps settings, so GitBook Agent opens draft change requests for content gaps automatically.
* Pull requests synced with Git Sync now get [one preview](../documentation/docs-as-code/git-sync/github-pull-request-preview.md) and one in-app diff for the whole site, instead of one per space, so you can review larger changes in a single tab. The site revision diff also shows page property, move, and link changes.
* You can turn the published docs MCP server on or off separately from the **Connect with MCP** page action, so you can use the MCP server without offering it to readers.
* Cards can show their cover image as a small icon above their content, for logos and other small images, with the new [**Cover style**](../documentation/create-content/blocks/cards.md#showing-covers-as-icons) option.
* New tables use the [vertical alignment](../documentation/create-content/blocks/table.md#column-options) you last picked for a table column.

### Fixes

* The editor no longer crashes when you paste content it has to clean up, after selected blocks are removed, or when you press Backspace near the start of a page or table cell.
* Math formulas no longer disappear after an undo, and pages with missing or invalid formulas export to Markdown and HTML without an error.
* The editor loads reliably in Chrome when you have several GitBook tabs open, and pages that crashed with “Something went wrong” because of a repeated internal block key open again.
* Saves no longer occasionally fail with a server error. Git Sync, new organizations, and new spaces no longer fail with “Revision already exists” or time out, and spaces open when many are opened at once.
* Change request diffs no longer show pages moved in the table of contents as new pages, or untouched text, images, and tabs as changed after a GitBook Agent edit. Comparing versions of a page with a very large paragraph no longer freezes.
* The comments panel has a comment box again and lets you comment on a whole change request from **All pages**. Review comment and revert buttons stay clickable on replacement paragraphs in split diff view, and change request lists with long descriptions load again.
* GitBook Agent can read and act on the comments of the change request you’re viewing, and changing its edit scope or generating change request details works on the first click.
* AI Assistant answers no longer show broken page links, and the AI Assistant dashboard no longer times out on sites with many questions.
* Pages reverted to recent content no longer drop out of search, and searching all sections from a versioned page no longer mixes in other versions.
* OpenAPI specifications linked to a URL refresh every 6 hours again. Organizations with more than 100 specifications see all of them, with search, and relative `$ref`s resolve against the specification’s folder.
* In pull request previews, **Download OpenAPI spec** downloads the specification from the pull request, and Git Sync previews no longer list a specification as changed when the pull request didn’t change it.
* Git Sync imports no longer fail when a site config moves a section’s default variant into another section.
* Team creators become team owners when your plan supports team ownership. Site access stays correct when a site’s default role changes during another update, or when someone joins a team while its site role changes.
* The members list no longer freezes or crashes after you remove a member and change pages.
* In tables, the Delete key works while you edit text in a cell. Tab blocks switch with the arrow keys, Home, and End, and headings from reusable content show in the editor’s “On this page”.
* Creating a tag from the name you typed in a tag picker no longer needs a label or color change first.
* Redirects whose source contains a `+` now redirect visitors instead of returning a 404 error, and non-default variants in a site’s home section no longer return a 404 error when the section slug matches a root page slug.
* Broken links now finds outbound links to missing pages on sites behind visitor authentication.
* Importing a large website keeps pages under their sections instead of moving most of them to the top level.
* Duplicated spaces keep each page’s last updated date, so published pages and the sitemap still show it.
* MCP clients no longer reject valid GitBook IDs, and GitBook MCP tools that publish a site, invite people, or call other services now say so in their hints.
* Links from GitBook to its documentation no longer open a “page not found” error.
* API reference pages no longer stutter or open a gap under the title when you scroll in Firefox, and hover cards explain links to unavailable or restricted pages.
* The Site Insights API can filter results by event, session, or visitor count, Site Ask requests with an invalid tool name return a validation error before streaming, and site redirect lists return a bad-request error for invalid page cursors.
* Expressions show free string visitor claims when you preview a site with a visitor segment.
{% endupdate %}

{% update date="2026-12-09" tags="new-releases,improvements,fixes" %}
## GitBook Agent asks before sensitive actions

GitBook Agent now asks you to approve sensitive actions, such as publishing a site or inviting members, before it runs them. The approval card names what the action affects in plain words, so you can check it before you say yes. The agent no longer publishes sites, changes who can see them, invites members, connects outside services, or reads site credentials on its own.

<figure><img src=".gitbook/assets/warning-prompt.png" alt="" width="375"><figcaption><p>GitBook Agent asks before inviting members, and shows the email and role first.</p></figcaption></figure>

The agent is also quicker. It starts answering each message about half a second sooner and makes simple site changes, such as a new site title or navigation, in fewer steps.

## Smarter search results on published sites

Site search now ranks results closer to what readers mean. Pages whose URL matches the search come first, titles match both singular and plural words, and sections can be found by the headings above them. When a single word finds nothing, search tries again with swapped letters corrected.

Pages with only media or no body text can now be found by their title, description, and search keywords. In [Insights](../documentation/analytics/insights/), the Search report no longer counts partial queries typed before the final search.

## Connect Jira and Linear to your site

Jira channels are now available on Ultimate sites. Add the `gitbook` label to a Jira ticket, and GitBook Agent drafts a change request from it. When you merge the change request, the linked Jira issue now moves to Done by default, so your issue tracker stays in step with your docs.

You can now add Linear as a connection on Ultimate and Sponsored sites. GitBook ingests your resolved Linear issues, so AI Assistant and GitBook Agent can use them. Jira channels and Linear connections both need GitBook AI turned on.

### Improvements

* Site admins can now see the members of teams that have a role on their site.
* The editor’s link popover has a clearer design, with filters for the current site and drafts. Card target links get the same filters, and the Open link in menu shows whether the default opens the link in the same tab or a new one.
* Links to other websites now show an arrow in the editor, as they do on published sites.
* You can upload local images and attachments to a change request through the API and MCP with a signed upload URL.
* You can filter AI Assistant analytics by the space or section an answer cites, and filter Traffic insights by visitor type, including every AI agent in one click. Site analytics also recognizes more AI agents, such as Exa, OpenCode, ZCode, and Azure AI Search, and shows other search engines and AI training crawlers in their own groups.
* In [Insights](../documentation/analytics/insights/), the Search report assistant now understands how site search ranks results and can edit page search keywords in a change request.
* [Enterprise audit logs](../documentation/account-and-billing/audit-logs/actions.md) now record when a file or website import is requested, started, completed, or fails. They also record change request reviewer requests, removals, and decisions, direct user and team permission changes on spaces and collections, and when manually triggered translations start, complete, or fail.
* Icelandic is now available as an AI translation language, and published sites can show their interface in Icelandic.
* You can share a GitHub pull request preview with an existing share link when published previews are turned on.
* On [OpenAPI](../documentation/create-content/openapi/) pages, switching servers now updates every generated request code sample, not just the Host header.
* The site ask API accepts `followupQuestions: false` to skip follow-up question suggestions, and the page content API accepts `format.markdown.anchors=all` to include every heading anchor in Markdown output.
* Opening Git Sync on a synced site shows its sync status, and starting a sync asks you to confirm which side it will overwrite.
* The change request inbox and overview now show how many blocks and library items a change request adds, changes, and removes, with a breakdown when you hover.
* Sites can now have up to 100,000 redirects, up from 50,000, and you can import up to 100,000 redirects at once from a CSV file.
* New passwords must be at least 16 characters long. A checklist shows both rules as you type.
* Admins can now require members to use two-step authentication. Members who haven’t set it up are disabled until they do. This is available to all organizations.
* The Authorized apps tab in your account’s Developer tools settings lists the apps and AI agents you’ve approved, with when you approved each one, and lets you revoke their access.
* On published sites, navigation, disabled buttons, and empty checkboxes have higher contrast, and trailing-slash redirects are now permanent (308) redirects.

### Fixes

* Large content is faster to edit. The editor no longer slows down on long pages pasted or written in the same session, or in spaces with hundreds of tags, and typing in long code blocks is faster. Editing, switching pages, and filtering the table of contents no longer freeze very large spaces, and searching sections in the sidebar or opening the site structure no longer freezes large sites.
* In [tables](../documentation/create-content/blocks/table.md), dragging inside a cell selects part of its text instead of the whole cell, and the “before” side of a change request shows a cell’s previous value.
* Reviewing a [change request](../documentation/collaborate/change-requests/) is clearer. Page diffs collapse unchanged content when the only change is inside a list, hint, quote, or columns block, and diff highlights show inside Expandable blocks. Unchanged pages and page descriptions are no longer marked as changed, pages under hidden parents show Next instead of Merge, and opening the editor from a change request lands on the changed page.
* In change request diffs, split code block diffs show only each side’s lines, and the collapsed page outline no longer covers block comment buttons. Removed and disabled members are no longer suggested as reviewers.
* Change requests that reordered the same pages as the main branch merge and update again. Merging right after your latest edits are saved no longer fails, and merges no longer stall for up to 30 seconds while GitBook’s merge service restarts.
* The create change request dialog reloads its list of drafts each time it opens, and a panel you reopen within 15 seconds shows the latest values.
* Git Sync exports no longer time out on long revision histories, and version history still loads after an empty page. Git Sync setup now explains when the GitBook GitHub app is suspended, blocked by an IP allow list, or uninstalled, instead of failing with a 400 error.
* GitBook Agent is more reliable. Stop always frees the agent, and stopping right after it edits a page no longer breaks the conversation.
* AI Assistant answers list only the pages they cite as sources, find content in the other variants of the section you’re reading, such as release notes, and no longer skip relevant pages when spaces share page IDs.
* Pages of a site section that adaptive content shows as the home no longer show “Page not found” when the section’s old URL matches one of its pages.
* API requests for page paths that differ only in URL encoding no longer return each other’s cached response.
* Dragging a page generated from an OpenAPI specification into the editor links to that page instead of creating a broken link.
* When an OpenAPI specification update moves the pages generated from it, their old URLs now redirect to the new pages automatically.
* OpenAPI blocks in spaces set to `fr-ca`, `es-mx`, or `es-419` now show in French or Spanish instead of English.
* Files in reusable content shared across spaces no longer show as deleted.
* Removing a custom hostname, following a redirect to a draft or removed space, and opening pages with Burmese headings no longer fail with a server error.
* Removing two teams from a site at once no longer leaves a member without site access while a team still gives them access to a site space. Admins also can’t remove a person’s or a team’s site access, or narrow the site default, while a team still gives access to the site’s spaces.
* People joining an organization that enforces SSO can sign in with SSO from the welcome screen, and confirming it’s you with an email link no longer leaves the dialog waiting.
* New connections show as syncing right after you add them, and their status updates without a reload when a sync fails or is skipped. Connector logos are centered in their tiles.
* On published sites, the search popover stays in place while the page scrolls and search remembers its scope when you reopen it. Header links no longer flicker or shift on low-resolution screens while a header dropdown is open, and Updates blocks move the date above each entry when space is tight. MCP search on published sites keeps the order of site search results.
{% endupdate %}

{% update date="2026-12-02" tags="new-releases,improvements,fixes" %}
## Faster site search you can tune

Search on published sites is now noticeably faster for everyone, because visitors’ browsers query GitBook’s search directly. If a network blocks GitBook’s API, search falls back to your site’s own domain. Keyword search also stays fast while its index catches up after a large content update.

You can now shape the results too. Add search keywords to a page in the editor, through Git Sync, or with MCP, and site search matches them, so readers find the page with the words they use. Published pages also include the keywords in their metadata. The new Search report in [Insights](../documentation/analytics/insights/) shows how often visitors search, which results they open, and the positions they click.

## Security alerts for admins

Organization admins now get an email and an in-app notification when someone changes a critical security setting. Alerts cover Security Assertion Markup Language (SAML) sign-in and SSO enforcement, admin roles, email domain joining rules and the default member role, invite links that grant admin access, and a site’s audience or Git Sync repository. Alerts about a site also go to that site’s admins. Each alert says who made the change and when, so you can review it quickly.

You can turn these alerts on or off under Critical security setting changed in your [notification settings](../documentation/collaborate/notifications.md).

## Heading 4 blocks

You can now add [Heading 4](../documentation/create-content/blocks/heading.md) blocks to your pages, giving long, detailed pages one more level of structure. Git Sync imports and exports them, and published sites display them.

<figure><img src=".gitbook/assets/26_12_02_h4_header@2x.png" alt=""><figcaption></figcaption></figure>

### Improvements

* You can now use relative links, such as `./faq` or `../guides/install#setup`, and the link picker suggests paths and headings. They’re especially useful in [reusable content](../documentation/create-content/reusable-content.md), where each link points to the matching page or heading in every space that uses the content.
* You can sign in with a passkey straight from the first sign-in screen, without entering your email.
* When you publish a site for the first time, GitBook asks you to choose its audience, so you know who can see it.
* The [tag](../documentation/create-content/content-structure/page/tags.md) picker groups tags by category, matching the tag library. Search results show each tag’s category and parent, so you can tell apart tags with the same name. The tag library also stays fast on spaces with hundreds of tags.
* The site structure editor is now searchable, so you can filter the site’s content.
* The editor’s link picker now has filters, so you can show only content from the current site and hide drafts.
* In organization settings, you can see and switch between the versions of an [OpenAPI](../documentation/create-content/openapi/) specification and link to a specific version. A specification with one version shows it as plain text. OpenAPI tag pages that use one page per operation now list their operations, with each HTTP method, after the tag description.
* In AI Assistant analytics, you can step through questions with previous and next arrows, then go back to the same place in the questions table. Analytics filters, such as a campaign filter, now stay in place when you move between reports.
* [Enterprise audit logs](../documentation/account-and-billing/audit-logs/actions.md) now record space moves, reordering, and transfers to another organization through collections, member removals after account deletion, default team grants on first SAML sign-in, and changes to site ads status and topic.
* Published pages with more than 50 entries in a single [Updates block](../documentation/create-content/blocks/updates.md) now show 20 entries per page, so long changelogs load without stalling the browser. Tag filters, links to an entry, RSS, and Markdown keep working.
* [Broken links](../documentation/analytics/broken-links.md) settings explain what each level does, and GitBook explains when it leaves a broken link open.
* When you skip importing content during onboarding, your new site starts from the sample site template.
* The Docs Embed now sends a navigate event to the page that hosts it.
* After you copy a new API token, the copy button shows a check mark.
* Sites can now have up to 50,000 redirects, up from 15,000, and you can import up to 50,000 redirects at once from a CSV file. We plan to raise this limit further.
* Change request lists load faster in large spaces.

### Fixes

* Editing and navigating large content is faster. Typing no longer lags in large tables, very long lists, or very long pages, and moving between pages from the table of contents is faster in large spaces.
* The editor no longer crashes when you apply or remove formatting, paste a link, or triple-click text while blocks are selected, or when you use a keyboard shortcut such as Select All before placing the cursor.
* Redirects to adaptive content variants that a visitor can’t access no longer loop. Links and redirects use a site’s active custom domain, and links to `/pages/<pageId>` on published sites open the page instead of a 404 error.
* Subpages of a site’s first page no longer show “Page not found” when a site section’s current or previous slug matches that page’s path.
* Links to GitBook pages in OpenAPI schema descriptions open the published page instead of the GitBook editor. You can pick YAML files directly when you upload an OpenAPI specification, and dropping something that isn’t a file on the upload field no longer causes an error. Failed OpenAPI imports show an error in the space instead of “No pages” or a status stuck on “Updating”.
* Edits are no longer lost when someone else saves or merges the same space at the same time.
* The site preview refreshes after a change request is merged.
* The reviewer picker loads more members as you scroll instead of listing only the first eight.
* Forms no longer submit twice, which crashed requests for a change request review.
* In narrow windows, breadcrumbs no longer overlap the tabs and buttons in the change request header.
* The mention menu in comments no longer fails with “Error while loading actions” on sites that contain a space you can’t access.
* Connections with revoked credentials or a wrong setting fail right away and say what to fix. Connections with a missing tag, a website that blocks crawling, or an unreachable URL also explain what to change.
* MCP sign-in works for visitors to authenticated sites served through a proxy, such as a custom subdirectory.
* Agents using MCP no longer lose page title changes made while editing the page’s content.
* File imports and uploads work on networks that block Cloudflare’s storage endpoint.
* The AI search index now keeps the full text of dense page sections.
* New organizations no longer show “Organization not found” for their site right after creation.
* Site Insights can filter by a visitor attribute name without that attribute in the results.
* Integration blocks that fail to load a dependency show the error inside the block.
* Wide content stays inside the columns of an Updates block instead of overflowing into the page outline.
* Copying a code block from the in-app site preview works.
* Sub-menus close when the pointer leaves their row or they lose focus.
* Screen readers link popover, dialog, and menu buttons to what they open, and announce the icon picker as a dialog.
* Tables with missing or duplicate row positions recover without losing cell contents.
{% endupdate %}

{% update date="2026-11-25" tags="new-releases,improvements,fixes" %}
## Organize tags with categories and nested tags

[Tags](../documentation/create-content/content-structure/page/tags.md#organize-tags-with-a-hierarchy) no longer have to sit in one flat list. In the tag library, you can now group tags into categories and nest tags one level under a parent tag, so a large set of tags is easier to browse and manage.

Categories and nested tags work with Git Sync, AI edits, and the API. Through the API, you can also list a space’s tags with the number of pages that use each one, and filter a space’s pages by tag.

## Read-only personal API tokens and IP restrictions

Following last week’s expiration dates and last-used times, personal API tokens get two more controls. When you [create a token](../developers/gitbook-api/authentication.md#token-access), you can now choose its access: Read only, or the same permissions as your account. The API refuses any operation that isn’t safe for read-only access, which limits what an exposed token can do. Existing tokens keep their current access. You can also [allow or deny specific IP ranges](../developers/gitbook-api/authentication.md#restrict-a-token-by-ip-address) for a token, so it’s refused from addresses you don’t trust.

When you rotate a token, you can keep the previous secret working for one hour or 24 hours while you update your integrations, or stop it right away. We’ve also improved security in how tokens are stored.

## Choose who can use AI Assistant

Site admins can now limit [AI Assistant](../documentation/ai-for-your-readers/gitbook-ai-assistant.md) and AI search to visitors who match an [adaptive content](../documentation/publish/adaptive-content/adapting-your-content.md) condition, for example only signed-in visitors. You can offer AI answers to the audience you choose, such as your own customers, without opening them to every visitor.

## Suggested reviewers for change requests

[Change requests](../documentation/collaborate/change-requests/) now suggest who should review them. Suggestions start with the people who edited the changed pages, then the space’s recent reviewers, and only include members who can review the space. You can request a review in one click without hunting through the member list.

Sending a change request for review again also keeps the reviewers you picked, instead of adding everyone with review access.

## Fix broken links automatically

[Broken links](./#broken-links) can now fix the links it finds for you. Once a site admin turns it on, GitBook redirects the broken URLs it is confident about after each audit, and drafts the remaining fixes for you to approve.

### Improvements

* You can now sign in to GitBook with a passkey. Add, rename, and delete passkeys in your account settings, choose where to save a new one, and use a passkey to confirm it’s you. Adding a passkey requires a verified email address.
* You can now rename personal API tokens in [Developer settings](../documentation/account-and-billing/account-settings.md). A details dialog shows each token’s status, dates, and IP rules.
* Whoever creates a space is now its [Admin](../documentation/collaborate/member-management/permissions-and-inheritance.md), including drafts that site Editors add as a section or variant, so they can set up Git Sync on them. For a space created in a site, the Admin role ends if its creator is removed from the site. Spaces created before this change keep their current permissions.
* Page actions can now be shown only to visitors who match an [adaptive content condition](../documentation/manage-your-site/customization/extra-configuration.md#control-page-actions-with-adaptive-content), for example showing Edit on GitHub only to internal visitors.
* You can now choose whether each link opens in the same tab or a new tab, instead of relying on one site-wide rule for every link.
* When you add a [section](../documentation/manage-your-site/site-structure/site-sections.md) to a site from Content navigation, you can import content into it directly, then name the section and follow the import’s progress.
* [Content gaps](../documentation/analytics/content-gaps.md) can be filtered by how many sources back them, such as 10+ sources, so you can start with the gaps that have the most evidence.
* New sites have published change request previews turned off by default. The setting also explains that signed-in members can still preview changes.
* When a site turns off published change request previews, links to a published change request or revision now redirect to the site preview.
* Search on published sites shows results sooner as you type.
* Browsers can search a published site from the address bar.
* The embedded Assistant uses the site’s suggested questions.
* The Docs Embed sends an Escape event to the page that hosts it.
* Git Sync can import spaces with up to 7,500 pages.
* The site analytics API pages through results beyond the first 1,000 rows with `page` and `next.page`.
* Organization [audit logs](../documentation/account-and-billing/audit-logs/actions.md) record collection creation, settings changes, moves, transfers, and deletion.
* [GitBook Agent](../documentation/gitbook-agent/overview.md) settings explain how organization and site instructions combine.

### Fixes

* Editing long pages is faster. Typing no longer slows down with each keystroke on very long pages or in very long code blocks, and drag-selecting blocks follows the mouse instead of freezing the editor.
* Site search recovers more reliably from temporary network or database errors. When it’s safe, GitBook keeps the last indexed version of a page if reindexing fails. Reindexing unchanged content no longer rewrites its search entries.
* Revert changes on a page in a change request restores its title, description, and other page settings along with its content, and undoing a revert brings the changes back. The API’s `revert_page` operation also restores page properties when it reverts a whole page.
* Comment notifications are sent for comments on a page created moments earlier.
* Content updates no longer fail on tables whose rows share an order index.
* Listing more OpenAPI specification versions than fit on one page no longer returns an error.
* On OpenAPI pages, the copy button uses the current page’s server URL instead of the previous page’s.
* AI Assistant no longer fails when an MCP server has a tool with the same name as a built-in tool or another server’s tool.
* GitHub, Intercom, and Zendesk connections whose access was revoked now say so.
* GitLab Git Sync now validates new connection URLs and asks for fresh credentials when you change your GitLab instance.
* Intermittent “connection reset” database errors no longer fail Git Sync runs and API requests.
* Pages in some spaces that failed to load now load again.
* Sites published with share links show the share link URL in the site overview instead of appearing unpublished.
* You can delete an existing Jira configuration after downgrading a site.
* Published pages no longer stay busy in older Chrome versions, such as Chrome 130, because of the table of contents.
{% endupdate %}

{% update date="2026-11-18" tags="new-releases,improvements,fixes" %}
## See when your personal API tokens were last used

Following last week’s expiration dates for [personal API tokens](../developers/gitbook-api/authentication.md), **Developer settings** now show when each token was last used. We’ve made it easier to spot and delete a token that nobody uses anymore in the app, and the API also returns the last used time in the token list.

Plus, you can now rotate a personal API token from **Developer settings**, and GitBook emails you a reminder before one of your tokens expires.

## Know who asks AI Assistant questions

[AI Assistant analytics](../documentation/analytics/insights/ai-insights.md) now show whether a person or an AI agent asked each question. You can also filter the report by signed-in and anonymous visitors to compare how often AI Assistant answers each group.

### Improvements

* GitBook now generates recovery codes when you turn on two-step authentication, and you can generate new ones in your account settings. If you lose access to your authenticator app, sign in with a recovery code and confirm by email.
* Pro, Enterprise, and Community organizations can now verify their email domains, so people with a matching address can join automatically. Also, SAML just-in-time provisioning and SSO invites now use verified domains. Existing domains and SAML configurations keep working, and you can move them to verified domains.
* The page outline in the editor and on published sites now includes H3 headings, making it easier for users to jump to the content they need.
* Git Sync credentials now work only for the member who connected them. If you want to change the repository or branch of an existing Git Sync connection, you’ll need to authenticate again.
* Organization, content-sharing, and site invitations now flag addresses that need email verification and keep them in the form so you can retry.
* Enterprise audit logs now record members added by their first Security Assertion Markup Language (SAML) sign-in, and members promoted to admin when the last admin deletes their account.
* [Broken links](../documentation/analytics/broken-links.md) visit totals now count only people, not known bots. Links to your site’s own adaptive content pages are no longer reported as broken, and the list of affected pages on a broken link is now labeled **Pages**.

### Fixes

* [Git Sync](../documentation/docs-as-code/git-sync/) commit statuses now say why an import failed, such as a page referencing an unsupported file, instead of only asking you to contact support. Git Sync also explains what to do when the Git server can’t find the repository, and marks the repository or branch picker that failed to load, with details on hover.
* Git Sync exports no longer fail with a rate-limit error when a site exports many spaces to the same branch, and site spaces no longer show “Git provider rate limited the request” after a site-wide export.
* Git Sync no longer fails with “Failed to download” when a file name contains a `%` sign, and keeps the text of links inside HTML code blocks. When an import fails because a page references an unsafe file, such as a `.sh` script, the error names the file to remove.
* When a GitHub ruleset blocks a Git Sync push, GitBook explains how to let Git Sync through and links to the repository’s rules.
* Pages edited through the API or MCP no longer become unreadable or block Git Sync exports when blocks reuse the same key.
* Pasting content with an embedded image works again when the image’s alt text contains a slash. Annotations that contain a list can be edited again, and attaching a link no longer freezes the editor on sites with large spaces.
* Deleting an open comment thread no longer breaks the block it was on.
* In change request diffs, copying text from deleted content no longer causes an error, and a block that was copied while the original moved now shows the right text and link.
* Old section URLs redirect after you rename a section on a site with adaptive content, and old URLs of a renamed default section no longer redirect to themselves when they include a variant.
* Site redirects no longer disappear shortly after their destination page is added.
* Search and AI Assistant no longer show content that adaptive content hides from some visitors.
* Searching for a property ID such as `1.2.2.3.1.A` now finds the right page first and opens its section.
* Inline code stays readable on pages with a background cover.
* Small cards now render small on published sites too.
* Turning off change request previews for a site now takes effect.
* The MCP server’s search tool now searches only the site’s current language.
* Markdown generated from your pages now uses absolute links.
* AI translations no longer translate inline code, configuration keys, or strings in code samples.
* The **Preview** view of an unpublished site shows saved customization within a minute.
* Visibility condition examples no longer suggest number or free-text visitor claims, which conditions can’t use.
* Signing in to an authenticated MCP server no longer shows “This authorization link has expired” on sites whose authentication backend signs visitor tokens with HS384 or HS512.
* AI Assistant will now answer from keyword matches when it can’t process a search query, instead of failing to answer. Suggested follow-up questions now name their subject, so they make sense on their own.
* OpenAPI pages with malformed security requirements are now indexed for search, and exporting pages with many OpenAPI operations as Markdown uses less memory.
* Large HTML file imports no longer fail partway through.
* Integrations now show how to recover from connection, configuration, and input problems they report.
* Integrations fail to render less often.
{% endupdate %}

{% update date="2026-11-11" tags="new-releases,improvements,fixes" %}
## Set an expiration date for personal API tokens

Tokens that expire automatically are one less thing to keep track of, and they reduce risk if a token is ever shared or forgotten. When you create a personal API token, you can now choose when it stops working: 7, 30, 60, or 90 days, a custom date, or never. New tokens expire after 90 days by default.

If you choose **No expiration**, GitBook reminds you that the token stays active until you delete it. We recommend it only for long-running integrations that are hard to update. Store the token somewhere secure and delete it when you no longer need it.

You can also set an expiration date through the API with the `expiresAt` field.

<figure><img src=".gitbook/assets/26_11_10_api_token@2x.png" alt="The Create an API token dialog with a label field and the expiration menu open, showing 7, 30, 60 and 90 days, Custom, and No expiration"><figcaption></figcaption></figure>

## Copy and paste table cells

You can now select a range of cells in a [table](../documentation/create-content/blocks/table.md) and copy, cut, or paste them. You no longer need to move content one cell at a time.

Paste copied cells into any table row. The table grows to fit cells that run past its edge.

## Search AI Assistant questions

In [AI Assistant analytics](../documentation/analytics/insights/ai-insights.md), you can search visitors’ questions by text and filter the report by pages that answers cite. You can see what readers ask about a specific page without scrolling through every question. The API offers the same page filter through `citedPage`.

On published sites, [AI Assistant](../documentation/ai-for-your-readers/gitbook-ai-assistant.md) reminds visitors not to share sensitive personal information. It also doesn’t recommend competitors when a visitor asks for alternatives.

### Improvements

* You can now rename a GitBook Agent conversation directly from its title or from the conversation menu.
* Sites with authenticated access now serve their `robots.txt` file without requiring sign-in.

### Fixes

* File uploads work again, including Word and Markdown files imported into GitBook.
* Large Git Sync exports no longer time out when other exports update the same branch, such as a site-wide export to one repository.
* Commenting on a table cell in a change request’s split view opens one comment box and no longer breaks the table.
* Cutting selected table cells no longer deletes the whole table. Pasting after clicking in the editor now pastes at the clicked location.
* Dark-mode images now load in the Markdown version of published pages.
* A failed published-site search is no longer cached, so another search can return results.
* Encoded links on proxied sites now redirect to the public URL instead of showing a 404 page.
* The published docs MCP server now finds pages by their `.md` URLs instead of returning “Page not found”.
{% endupdate %}

{% update date="2026-11-04" tags="new-releases,improvements,fixes,security" %}
## Manage variables and tags through the API

Following last week’s release of reusable content, the change request content API now covers [variables](../documentation/create-content/variables-and-expressions.md) and [tags](../documentation/create-content/content-structure/page/tags.md) too, so integrations can work with the same library content you edit in GitBook.

You can create, change, and delete space variables, and set a page’s own variables from a `variables` field or `vars` frontmatter. Changing a single page variable no longer means resending the page’s other variables. Tags can be created, renamed, restyled, and deleted through the API and the GitBook MCP server.

Pages inserted through the API with a `stableKey` now keep their page ID when they’re deleted and created again, so links to them keep working.

## Add a secondary brand color to your docs

Sites can now set an optional secondary color next to the primary color in [customization](../documentation/manage-your-site/customization/icons-colors-and-themes.md), with separate values for light and dark mode. Published sites use it for secondary buttons, and you can apply it to text, highlights, icons, and tags. Sites without a secondary color keep their neutral colors.

## More detail in site analytics

You can now choose the time zone of the **Active hours** chart in [site analytics](../documentation/analytics/insights/). CSV exports from site insights now include page URLs. In [AI Assistant](../documentation/analytics/insights/ai-insights.md) conversation details, you can also see the claims of the visitor who asked a question.

### Improvements

* You can now add tabs inside [expandable](../documentation/create-content/blocks/expandable.md) blocks.
* You can preview a site’s customization as a specific visitor segment, so sites whose content sits behind adaptive content conditions no longer show “Content not found” in the preview.
* GitBook Agent now shows which change request it’s working in, and you can open that change request or start a new chat in another one.
* Delete confirmations for files, tags, and variables now name the item you’re about to delete.
* Guests can now see the members of your organization, but not other guests.
* Adaptive content expressions are now validated when you save them through the API.
* Searching for an existing space now lists the closest match first.
* OpenAPI models pages on published sites now have a search input to filter models.
* Long tab titles on published sites are now truncated, instead of moving tabs into a menu.
* Published sites can now be embedded in iOS apps built with Ionic or Capacitor.
* Updates to the RSS feeds now keep the structure of lists, paragraphs, and code blocks.

### Fixes

* Your cursor and selection now stay in place when collaborators edit the same page, and the editor no longer freezes for a moment when you switch back to the GitBook tab.
* Change request diffs now show page variable values instead of “(empty string)”, number list items correctly, and show a replaced page or heading mention only on its own side of a split diff.
* A site section’s own tint color, including “No tint”, no longer reverts to the site’s tint after saving.
* Links to a space outside the current site, like a reusable content’s “Shared from” link, now open the space instead of showing “Space not found”.
* Git Sync imports no longer clear the content of pages that weren’t changed in the import.
* Signing in with Google now works when your browser blocks the sign-in popup.
* OpenAPI operations that use tags not declared in the spec now appear in the API reference.
* Quoted searches on published sites now find visible pages even when restricted pages match the same phrase.
* On sites with long pages, llms-full.txt is now split into parts, so AI agents can read it instead of getting an error.

We would also like to acknowledge [ACylaa](https://github.com/ACylaa)’s contribution to making GitBook a more secure platform.
{% endupdate %}

{% update date="2026-10-28" tags="new-releases,fixes" %}
## Create and edit reusable content through the API

You can now create, update, and delete [reusable content](../documentation/create-content/reusable-content.md) in a change request through the API. Pages in the same request can include the reusable content you create, and renaming it or replacing its body updates every page that includes it.

An include that doesn’t match any reusable content is now rejected with an error that names it, instead of being silently removed from the page.

## Use GitBook more easily on your phone

The GitBook app is now easier to use on a phone. Text fields no longer zoom the page, menus no longer open the on-screen keyboard, and change request diffs stack to fit the screen. The sidebar closes after you follow a link in it, and GitBook Agent stays minimized when a page loads.

### Fixes

* [Broken links](../documentation/analytics/broken-links.md) no longer reports API endpoints that answer with a 405 status, or links behind a login page, as broken outbound links.
* Large Git Sync imports and exports, including to GitLab, no longer fail with “Git authentication failed” when your credentials are valid.
* Opening a site in an organization you’re not a member of now shows the “no access” page instead of a crash.
* Adding a variant to a site section no longer removes the option to hide that section from navigation.
* File downloads that request only part of a file, such as resumed downloads, no longer fail.
* “Try again” on the last onboarding step now creates your organization after a failed attempt.
* Closing the site invite dialog and then going to account settings no longer causes a crash.
{% endupdate %}

{% update date="2026-10-21" tags="new-releases,improvements,fixes" %}
## Ask GitBook Agent about your analytics

<figure><img src=".gitbook/assets/analytics-in-agent@2x.jpg" alt="A screenshot showing GitBook Agent answering questions about analytics and creating a custom chart"><figcaption></figcaption></figure>

GitBook Agent can now create custom reports for you based on a question.

Click the new **Ask GitBook Agent** button in [site analytics](../documentation/analytics/insights/) and you can ask the Agent anything about the data from your site. It can answer questions based on that data, and build charts in the conversation to support those answers — including ones no built-in report covers.

Analytics answers in GitBook Agent are available on the Ultimate and Enterprise plans.

## Find broken links to other websites

<figure><img src=".gitbook/assets/broken links@2x.png" alt="A screenshot showing the broken links interface in GitBook"><figcaption></figcaption></figure>

[Broken links](../documentation/analytics/broken-links.md) now also checks the links on your site that point to other websites. GitBook rechecks these external links regularly, and each finding says what failed — a domain that doesn’t resolve, a timeout, or a broken redirect — so you can tell a dead page from a temporary problem. Placeholder and example domains aren’t flagged.

When a whole domain stops resolving, all of its links show as one finding that lists every affected page. To fix them, ask GitBook Agent: it will create a single change request that updates all the broken outbound links within a space in a single change request for you to review.

## Broken links stay in sync with your redirects

Each finding on the [Broken links](../documentation/analytics/broken-links.md) screen now has one clear state: open, resolved, or ignored.

Adding a redirect — including a wildcard or a bulk import — resolves the broken links it covers, and removing the redirect reopens them, so the list always matches your site’s redirects. Each finding offers only the actions that fit its state, and resolving one applies its redirect.

## MCP and API edits keep your links intact

When you or an AI tool edit a page through the [GitBook MCP server](../documentation/docs-as-code/gitbook-mcp.md), existing hyperlinks are kept, and internal links use stable references that survive the edit.

Updates to change request content through the API can also include the revision you expect to change, so an update only applies when the content hasn’t changed since you read it. The MCP server guides AI tools through these checked updates.

## Conditions for section groups in your site navigation

You can now add [adaptive content](../documentation/publish/adaptive-content/adapting-your-content.md) conditions to a section group in your docs’ navigation bar, from the site structure screen or through the API. A whole group of sections can then show only to the visitors it’s meant for.

### Improvements

* Site analytics reports now end with the last full day, in UTC, instead of including today’s partial data. When a range covers only part of a week or month, its label shows how many days it includes.
* Site creators can now manage [site redirects](../documentation/publish/site-redirects.md), helping more people than site admins fix issues with links in your docs. Other site settings stay admin-only.
* You can move spaces that aren’t in any site from **All content**, using **Move space to…**.
* The site sidebar remembers which sections you expanded or collapsed for each site, so your navigation stays the same between sessions.
* We’ve improved **My drafts** list of change requests so that it loads faster, helping you find your content quickly.
* Website connections can import very large pages that used to fail, and adding the same website twice is now rejected, even with different letter case or a trailing slash.
* On sites that already have content, GitBook Agent creates new sections and variants as drafts instead of making them live immediately.
* A deleted style guide space now shows the style guide empty state instead of “Space deleted”.
* In organizations that enforce single sign-on with Security Assertion Markup Language (SAML), you can add only existing members to sites and spaces, not invite new people.

### Fixes

* A broken link that a redirect already covers, but with different capitalization, now closes instead of staying open.
* On Broken links, the resolve button leads with an action you can take, instead of showing a disabled one.
* Headings at the start of [reusable content](../documentation/create-content/reusable-content.md) are kept when you import through Git Sync.
* Large AI translations no longer fail partway through. A translation that does fail now shows as failed, instead of looking stuck.
* Images that can’t be optimized now load on published sites, instead of failing.
* In change request diffs, code blocks, including Mermaid diagrams, show one version instead of mixing old and new text. Revert and comment buttons also stay clickable in the stacked diff view.
* The table of contents in the editor scrolls to the page you open, including a page you’ve just created.
* Moving through the insert block palette with the arrow keys no longer jumps around in Safari.
* Long repository and space names in the Git Sync progress no longer cover other content.
* Text inputs in integration configuration screens display correctly again.

{% hint style="success" icon="star-sharp" %}
We would also like to acknowledge [ACylaa](https://github.com/ACylaa)'s contribution to making Gitbook a more secure platform.
{% endhint %}
{% endupdate %}

{% update date="2026-10-15" tags="new-releases,improvements,fixes" %}
## See the size of a change request at a glance

<figure><img src=".gitbook/assets/diff-counter@2x.png" alt="A screenshot showing the new Git-style diff counter in GitBook"><figcaption></figcaption></figure>

Every change request now shows how much it changes in a space. A Git-style counter shows additions, modifications, and deletions, while a bar shows the share of each, so reviewers can tell a typo fix from a full rewrite before they open it.

The change request overview also shows what the change request merges into and which docs sites it publishes to, in one line under the title. Links attached to a change request appear as distinct chips.

## Turn an OpenAPI spec into a full API reference

<figure><img src=".gitbook/assets/agent-api-import@2x.png" alt="A screenshot showing GitBook Agent turning an OpenAPI spec into full reference docs"><figcaption></figcaption></figure>

GitBook Agent, the GitBook API, and the GitBook MCP server can now publish an OpenAPI specification as a full API reference, instead of a single page.

## Improved site overview

The site overview has been redesigned. It brings together a **Get started** section, options to import content, buttons to connect over MCP, recent activity, and analytics.

Empty spaces and pages show the same import options and MCP buttons, so you can start filling a new space from where you are.

### Improvements

* Adaptive content has a new `visitor.isAuthenticated` condition to check whether a visitor is signed in. `visitor.isSet` is deprecated.
* If your permissions don’t let you view integrations, the integrations dialog now shows that permission error instead of a generic failure.
* GitBook Agent now knows your name and your role in the organization, so it can provide a more personalized experience.
* When you read a page as Markdown through the API with `dereferenced=false`, reusable content references are kept.
* Website connections wait longer for large or slow sites to finish crawling. A crawl that runs out of time reports a timeout, instead of wrongly showing bot protection.

### Fixes

* Connection syncs no longer fail straight away with an internal error, on empty Pylon pages, or on YouTube videos that can’t be summarized.
* Resolving conflicts in a change request no longer duplicates tables when you merge.
* The editor no longer jumps while you scroll in Chrome and Edge on Windows. Embeds, integrations, OpenAPI blocks, and expandables keep their height when they reload.
* Fixed a bug that could sometimes cause the app to crash when adding a translation from the site structure page.
* Redirects on the old URL paths of a deleted site now work.
* Each content gap question now links to its question page.
* On published sites, button labels inside success hints are easier to read, the table of contents no longer jumps to the top when you open a nested page, and some API reference pages no longer fail with a Cloudflare error.
* Published sites served through Vercel’s firewall now pass its security checkpoint.
* If your email domain gives you access to an existing organization, sign-up now shows the organization picker.
* The table of contents toggle no longer covers the notifications panel.
{% endupdate %}

{% update date="2026-10-07" tags="new-releases,improvements,fixes" %}
## Write more of your content through the API

You can now read a page through the GitBook API, edit it, and write it back without losing any of its structure. Before, some block combinations that came back from a read would get rejected on write, so a page couldn’t always make the round trip.

Writes now support:

* Conditional blocks, embeds, and steppers inside expandables
* Blocks inside tabs
* Images in list items
* Conditional blocks inside columns
* URL and action buttons
* Math, expressions, and mentions inside links

### Improvements

* You can now add expandable blocks inside [tabs](../documentation/create-content/blocks/tabs.md).
* You can now create a GitBook account while connecting the [GitBook MCP server](../documentation/docs-as-code/gitbook-mcp.md) or CLI, for example from `gitbook login`, instead of signing up separately first.
* The Git Sync setup step has an **Open repository** button next to the source repository, so you can jump straight to the connected repo.
* The content sidebar footer has an MCP button that opens your MCP settings.
* The **Agents & MCP** analytics report groups unnamed MCP clients into a single row, instead of four separate “unidentified” rows.

### Fixes

* You can now turn off emails for reviewed change requests in your notification settings. Approval emails used to arrive even after you unsubscribed.
* Fixed a bug that prevented you from editing a card’s target link, so you can now edit it as normal.
* Creating a new organization no longer lands you on a “Not found” screen.
* Content gaps keeps your filters when you go back to the list, and creators can open it without being sent back to the organization home.
* Git Sync options in site spaces follow your permissions, so creators no longer see a **Set up Git Sync** option they can’t complete.
* Fixed a bug that could sometimes cause an editor crash when merging a change request.
* After you update a change request, its diff no longer shows changes from other merged change requests.
* When you delegate a Linear issue to GitBook Agent, it starts work right away instead of only replying “Understood”.
* Long URLs in a site’s **Connections** table no longer hide the action menu.
{% endupdate %}

{% update date="2026-10-06" tags="new-releases" %}
## Introducing the new quality monitoring layer for your docs

<figure><img src=".gitbook/assets/Quality launch - blog (2).png" alt="A screenshot showing the new Analyze and Improve sections in the GitBook app sidebar"><figcaption></figcaption></figure>

We’ve just added new features that help you monitor the quality of your docs, and they’re available now from your site’s sidebar. The **Improve** section brings together the checks GitBook runs on your published docs. You can see what’s broken, missing, or off-style in one place. **Analyze** holds your rebuilt analytics reports.

Here’s what’s in this release, available now for all Ultimate sites and Enterprise customers:

* **Content gaps:** Shows the questions your docs don’t answer yet, ranked by severity, so GitBook Agent can fill them.
* **Broken links:** Finds the URLs visitors reach that return a `404` and suggests one-click redirects.
* **Style guide checks** are available now for up to three spaces at a time.
* **Analyze** has a rebuilt report for each audience, with comparisons against earlier periods.

### Content gaps

<figure><img src=".gitbook/assets/content-gaps@2x.png" alt="A screenshot of Content gaps in GitBook"><figcaption></figcaption></figure>

Content gaps shows where your docs fall short, based on what people ask. Once a day, GitBook compares visitor questions, support tickets, forum posts, and other records from your connected sources against your published content.

Each gap describes the problem, the evidence behind it, and a recommendation. GitBook ranks gaps by severity. When you’re ready to fix one, GitBook Agent can open a change request that fills it.

It’s a direct way to turn recurring support questions into docs before they create more tickets.

Learn more in [the Content gaps docs](../documentation/analytics/content-gaps.md).

### Broken links

<figure><img src=".gitbook/assets/broken-links.png" alt="A screenshot of Broken links in GitBook"><figcaption></figcaption></figure>

Broken links finds the URLs on your published site that visitors reach but that return a `404`. For each one, GitBook works out which page the visitor most likely wanted and suggests a redirect you can enable in one click.

GitBook ranks suggestions by traffic, so you can fix the URLs that matter most first. When a whole section moves, GitBook groups its URLs under one wildcard redirect. Once a redirect goes live or the page returns, the finding resolves automatically.

Any URLs GitBook can’t match stay in the list, alongside the reason and the pages GitBook Agent considered.

Learn more in [the Broken links docs](../documentation/analytics/broken-links.md).

### Style guide checks

<figure><img src=".gitbook/assets/style_guide_setup@2x.png" alt="A screenshot of style guide checks in GitBook"><figcaption></figcaption></figure>

You can now check an entire section of your docs site against your style guide to make sure all your content is following your rules. This is great for regular audits, or when you add a new rule to your guide.

Start a check from your [style guide](../documentation/create-content/styleguide/) for up to three spaces at a time. GitBook Agent opens one change request per space with the fixes it finds.

The **Checks** tab shows each space’s check status, when it last ran, and whether your style guide changed since.

Learn more in [the style guide docs](../documentation/create-content/styleguide/).

### Site analytics, rebuilt around your audiences

Our improved site analytics section now has a report for each audience:

* **Traffic:** The people reading your site, including page feedback and search.
* **Agents & MCP:** The large language models (LLMs), coding agents, and crawlers that read your site through Markdown, `llms.txt`, and your site’s MCP server.
* **AI Assistant:** The questions that visitors ask and how well your content answers them.

Every report shares the same filters and shows today’s data as it arrives. You can compare any report with the previous period or the same period last year. Stat tiles show the change alongside the earlier figure, while charts draw the earlier period under each series. Breakdown rows show a trend arrow.

Learn more in [the analytics docs](../documentation/analytics/insights/).
{% endupdate %}

{% update date="2026-09-30" tags="new-releases,improvements,fixes" %}
## GitBook Agent can split big tasks across parallel agents

<figure><img src=".gitbook/assets/background-agents@2x.png" alt="A screenshot showing background agents working within a GitBook Agent conversation"><figcaption></figcaption></figure>

[GitBook Agent](https://app.gitbook.com/s/NkEGS7hzeqa35sMXQZ4X/gitbook-agent) can now split a large task across several background agents. They work in parallel, and the Agent combines their findings and results into one conversation. That means broad questions and multi-page edits can finish faster, with specialized background agents picking up tasks.

Conversations are also cleaner. Tool calls, thoughts, and background agents align on one grid. You can open any background agent’s conversation with one click. The Agent also reads pages in parallel, making workflows faster and more efficient.

## Pick channels, repositories, and teams during channel setup

<figure><img src=".gitbook/assets/channels-setup.png" alt="A screenshot showing the new channels setup screen in the GitBook app"><figcaption></figcaption></figure>

When setting up a new [channel](../documentation/gitbook-agent/channels.md) with your Slack workspace, GitHub account, or Linear workspace, you’ll now set up the tool first. You can then select the Slack channels, repositories, or Linear teams GitBook should handle from a list — so you no longer need to look up specific names or IDs by hand.

Plus, channel configurations now show their scopes and roles at a glance and highlight any that still need setup. Change requests that the Agent opens from a Linear issue also stay in sync with that issue, with its details shown in the change request overview.

### Improvements

* Enterprise audit logs now record agent instruction, custom font, OpenAPI specification, and translation changes, and clearly mark actions GitBook Support takes on your behalf — so you have a fuller trail of what changed and who changed it.
* Published sites now serve Markdown to ChatGPT Search’s crawler, so ChatGPT Search can index your docs in a more LLM-friendly language.
* You can now export AI Assistant answers as a CSV, with one row per answer, from the Questions table, giving you more data to analyze answers alongside questions.
* You can now set your organization’s support cost through the API — so the AI Assistant report can more realistically estimate the support savings your docs deliver.
* Each part of a paginated llms-full.txt now says at the top which part it is and links to the previous and next parts, so AI tools that would otherwise only extract a single page know to fetch the rest.
* The column resize handle is now visible and easier to grab, so resizing columns takes less precision.
* When a site visitor selects a tab or selection option on a published page, other tables and card grids with the same options automatically switch to match their selection. So if a site visitor selects macOS as their platform in a tab block, all other tab blocks will automatically switch to the macOS tab to make browsing easier.

### Fixes

* Fixed an issue that meant tables and other nested content sometimes appeared as blank gaps when reviewing a change request.
* Fixed an issue that meant the version history side panel flashed its loading state and lost your place when you closed it or switched revisions.
* Fixed an issue that meant GitBook Agent didn’t reply to Linear messages when the connection was limited to specific teams.
* Fixed an issue that caused a double scroll in GitBook Agent conversations, where long answers scrolled inside their own box and short ones left a blank gap.
* Fixed an issue that meant search and the Assistant linked to the .md version of pages from connected websites rather than the rendered docs page.
* Fixed an issue that meant deleted page content didn't show correctly in the change request overview.
* Fixed an issue that made the resolve action on comments hard to find, and showed review comment groups below their diff block.
* Fixed navigation issues after creating a space’s first change request, creating or removing a site item, or when a Git Sync import fails during a merge.
* Fixed an issue that meant clicks between cards selected the whole cards block. Hovering a block’s edge now shows its selection border, and clicking outside deselects it.
* Fixed issues in the link palette. Editing an existing link now shows the right results, pages are found by their link title, and pages no longer appear twice.
* Clarified the page options menu to make it clear that hidden pages are still indexed by search, search engines, and LLMs unless indexing is turned off.
* Fixed an issue that meant sites published or unpublished during immediate billing changes weren't recorded in audit logs.
{% endupdate %}

{% update date="2026-09-22" tags="new-releases,improvements,fixes" %}
## Style guide checks

<figure><img src=".gitbook/assets/style-guide-checks.png" alt="A screenshot showing the new Style Guide checks screen in the GitBook app"><figcaption></figcaption></figure>

We’ve added an option to run a style guide check for your site content. You can start up to three style check change requests directly from the [style guide](../documentation/create-content/styleguide/) itself — GitBook Agent opens one change request per space with the fixes it found. You can keep an eye on the open checks waiting for review in the new **Checks** tab, which shows when the last check ran and whether the style guide has changed since.

This is great for running regular site audits to make sure recent updates meet your style guide, or for running a site-wide check when you update your style guide with new rules.

Learn more in [the style guide docs](../documentation/create-content/styleguide/).

## Merge table cells

<figure><img src=".gitbook/assets/merge-table-cells@2x.png" alt="A screenshot showing how you can merge table cells in the GitBook app"><figcaption></figcaption></figure>

You can now merge adjacent text and number cells in tables, horizontally or vertically. Click-and-drag (or hold <kbd>Shift</kbd> and press an arrow key) to select cells, then merge from the cell menu.

Merged cells will appear on your published site, and through Git Sync they export as native `colspan` and `rowspan` attributes. Learn more in [the table docs](../documentation/create-content/blocks/table.md).

### Improvements

* We’ve improved prompt blocks by giving them a single button that sends the prompt straight to Claude, Codex, or Cursor, and remembers your choice — so readers can run a prompt in their tool of choice in one click.
* You can now duplicate items from the site sidebar and from rows on the content screen — so you can reuse an existing site structure without rebuilding it every time.
* Each reviewer’s outcome now appears as a badge on their avatar in the reviewers list and comments panel, so you can see where a review stands without opening it.
* Formatting shortcuts, such as <kbd>Cmd</kbd> + <kbd>B</kbd>, can now be applied to a whole block selection, making it easier to format several blocks at once.
* Enterprise audit logs now record site redirect and channel configuration changes — so you can trace who changed how readers are routed and how the agent is connected.
* The GitBook MCP server and published-site MCP servers now publish a server card, making it easier for MCP clients to discover them and what they offer.
* Article links in the analytics table are now clickable, so you can jump straight to the page you’re looking at.
* Deleting a channel configuration now asks for confirmation with a clearer explanation of what will be removed — so you don’t disconnect a channel by accident.
* Reordering pages in the table of contents within the app is now faster and smoother — so moving pages on large spaces no longer lags.
* If you use Intercom for support on your docs site, the Intercom launcher now hides when the Assistant opens — so the two don’t overlap on your published site.

### Fixes

* Fixed an issue that meant moving a page broke its translated URLs. Redirects now apply to translated pages, and old translated URLs redirect instead of returning a 404.
* Fixed an issue that meant redirects only matched their source path with the exact letter case.
* Fixed an issue that meant adding a space to a site overwrote the space’s existing Git Sync configuration.
* Fixed an issue that stopped the sidebar loading for members who can only access a site through one of its spaces.
* Fixed an issue that stopped new users from automatically joining an organization by their email domain.
* Fixed an issue that meant GitBook Agent conversations could get stuck retrying, or end a conversation without ever answering.
* Fixed an issue that meant asking GitBook Agent to fix a finding could fail when the page contained an OpenAPI block without a method.
* Fixed an issue that meant the HubSpot connector could hang on errors or hit rate limits while ingesting tickets.
* Fixed an issue that meant a change request’s comment counts and state didn’t update straight away when a comment was posted, edited, deleted, or resolved.
* Fixed an issue that meant image blocks could cause scroll jumps in the editor.
* Fixed an issue that prevented links to legacy integration screens from opening.
* Fixed an issue that made MCP analytics hard to find. The Agents report is now called Agents & MCP, and old MCP links open it.
* Fixed an issue that meant updating change request content through the API could time out or fail when it included computed content.
* Fixed an issue that meant member removals made during immediate billing plan changes were missing from audit logs.
{% endupdate %}

{% update date="2026-09-16" tags="new-releases,improvements,fixes" %}
## GitBook Agent: a persistent dock for everyone in your organization

GitBook Agent now lives in a persistent dock, rather than a floating panel or the `~/agent` screen — so it keeps working as you move between pages.

Anyone in your organization can now use the Agent with their own permissions. It reads what they can read, and edits and comments only where they can — and it tells you when it can’t complete a task, rather than failing silently. You can anchor the dock beside your content so it stays in view, resize it, and set an edit scope to steer changes toward the page you’re on or whatever changed during the conversation.

The Agent also brings every connection in a Slack, GitHub, or Linear channel together, so it can answer questions and open change requests in the same thread across all your connected sites.

### Improvements

* The **Changes** section of a change request now uses a file explorer. Reviewers can see everything a change request touched in one place and jump straight to it.
* You can now review library changes individually with clearer highlighting and easier navigation in the **Changes** view.
* Site redirects can now be permanent and use HTTP `308`, rather than always redirecting temporarily.
* You can now export your organization’s filtered audit logs as a CSV file.
* Audit logs now record custom-domain validation outcomes. You can trace what happened to a domain in the log.
* You can now move section groups within your site structure, not only individual sections.
* Table and Card blocks can now live inside a Hint block.
* Now the anchor links layout option controls where in-page links to headings appear. It’s off by default on landing pages.
* Git Sync now supports external links in your site structure configuration. Manage them alongside the rest of your docs-as-code setup.

### Fixes

* Fixed an issue that could cause data loss when you deleted the last site section with external links remaining.
* Fixed an issue that could make Git Sync and Markdown or HTML imports hang or run out of memory on pages with hundreds of images. Imports also ran slowly on pages with hundreds of tables.
* Fixed an issue that crashed the site analytics screen after you hovered over a chart.
* Fixed an issue that re-translated, and re-charged, unchanged text on every run.
* Fixed an issue where the page feedback CSV export omitted the feedback comment, page link, and rating time.
* Fixed an issue where the latest edits were missing from diff view after you requested a review.
* Fixed cursor and selection bugs in table cells. Dragging, Shift+Arrow, and Backspace no longer jump the cursor.
* Fixed an issue where you could lose your cursor after scrolling away from nested text and back. This affected lists, hints, quotes, columns, and stepper steps.
* Fixed false positives in Broken links checks. Private GitHub, GitLab, and Bitbucket repositories, CNAME hosts, and external links with a placeholder hostname or custom port no longer appear broken.
* Fixed an issue where zoomed images and fullscreen Mermaid diagrams rendered under the agent panel or their dialog.
* Fixed an issue where toasts stayed white in dark theme, hid their close button, and could cover the agent conversation.
* Fixed an issue where right-clicking inside an overlay closed it.
* Fixed inaccessible button text in a read-only hint in the editor.
* Fixed an issue where inline Ask AI buttons opened the wrong assistant rather than the assistant configured for your site.
* Fixed an issue where keyboard focus escaped published search. Search could also forget a linked page’s configured destination.
* Fixed an issue where the cookie banner appeared before integrations could register.
{% endupdate %}

{% update date="2026-09-03" tags="new-releases" %}
## New! Full site support with Git Sync

{% embed url="https://youtu.be/1ueoIZkQwX8" %}

You can now [sync an entire docs site with a single Git repo using Git Sync](../documentation/docs-as-code/git-sync/). This doesn’t just make it easier to import and edit your docs using docs-as-code workflows — it also pairs with new site-level permissions to improve agentic workflows.

Previously, Git Sync was only possible at a content level: you could sync individual spaces, but not your entire site. This meant adding more content required the manual work of creating a space and setting up Git Sync in the right folder.

Now, you can set up Git Sync for a whole docs site, with all the content in a single repo. Each site maps to a directory in your file structure, and the Git Sync process is now focused around `gitbook-docs.yaml` .

If you’re setting up a new site for the first time, the app will help you set up Git Sync from your site’s sidebar — either pulling from existing content, or creating a new site and building the `gitbook-docs.yaml` file using your coding agent.

If you want to switch your existing space-level Git Sync to site-wide Git Sync, you can manage the migration from your site dashboard. The app will guide you through the process, with any spaces switching to the site’s repository that you choose. You have control over the configuration and content mapping, so you can manage the site content and structure however you like.

Head over to [our Git Sync docs](../documentation/docs-as-code/git-sync/) to find out more, or check out [our guide to site-wide Git Sync to set it up for your own docs](../guides/editing-and-publishing-documentation/how-to-sync-your-entire-docs-site-with-a-git-repository.md).
{% endupdate %}

{% update date="2026-09-02" %}
## Add external links to your site navigation, plus list spaces multiple times

You can now add links to external pages to your docs site’s top nav, giving you more ways to promote important pages outside of your docs.

You can also now hide a section from your site navigation, so readers only see the sections you want to show.

We’ve also made it possible to include the same GitBook space in multiple places within the navigation. So if you want to list some content in two drop-down [sections](../documentation/manage-your-site/site-structure/site-sections.md), you can now do that — without needing to duplicate the content internally and maintain both versions.

This is great if your nav is organized by use case or reader persona, but you have content that’s relevant to everyone. It’s also useful for [versioned documentation](../documentation/manage-your-site/site-structure/variants.md) when there haven’t been any documentation changes.

All three of these options are available now in [the **Site structure** page](../documentation/manage-your-site/site-structure/), accessible from the left sidebar.

### Improvements

* AI agents connected to GitBook over MCP can now list a site’s topics and subtopics, so they can filter Ask AI questions, answers, and stats by topic more easily.
* The audit log now records SAML provider and organization SSO enforcement changes.

### Fixes

* Fixed an issue that clipped charge axis labels that were in the millions.
* Fixed an issue that prevented large, unpublished spaces from indexing, which meant updated pages weren’t searchable
* Fixed a bug that meant audit logs by a custom date range could include or miss a day depending on your timezone.
* Fixed an issue with column blocks that changed their background color when a user hovered over one.
{% endupdate %}

{% update date="2026-08-27" tags="new-releases,improvements,fixes" %}
## New site-level permissions for controlling site management for humans and agents

We’ve rolled out new [site-level permissions](../documentation/manage-your-site/site-permissions.md) that give you more control over what people on your team can do in a live site.

These changes are essential as teams begin rolling out more agentic workflows to automate documentation management. The new controls give you the option to set permissions across an entire site, and choose who — whether they’re editing manually or using agents — can make edits, review, and publish changes to your site.

**A quick summary of what’s new:**

* Site-level permissions let you choose who can complete site-based actions and who can only edit site content
* Editors can edit content in change requests and add draft sections to a site.
* Reviewers can edit content and merge change requests and add draft sections to a site
* Creators can do everything a reviewer can, plus they can restructure the site: add, publish, rename, reorder, and delete sections and variants
* Admins can do everything across the site and the wider organization

Read more in [our site-level permissions documentation](../documentation/manage-your-site/site-permissions.md).

### Improvements

* We’ve simplified the [AI settings for your site](../documentation/ai-for-your-readers/gitbook-ai-assistant.md) to a single AI Assistant toggle. You can enable or disable it, and when you enable it you can choose the AI style — either the full Assistant or a more basic AI search.
* The version history now contains more context in breadcrumbs along the top of your window. They now show the title and number of the original change request, GitHub pull request, or GitLab merge request. They also consistently show a **Merged** badge, along with the active section or variant path on the related site.
* You can now choose to [add a separate font for H1, H2, and H3 headings](../documentation/manage-your-site/customization/icons-colors-and-themes.md#font-family) on your site, giving you more control over the look and feel of your published. You could combine a serif font for headings with a sans-serif font for the body copy, or any other combination you like.
* We’ve made the **Home** button at the top of the sidebar easier to find and more clearly labelled. It’s now easier to jump back to your main home screen to view all your sites and content.
* Deleting a docs site now requires typing the site’s title to confirm deletion to ensure the action isn’t completed by accident.

### Fixes

* Users searching your docs will now see each page’s description in the search results so page links can show page-level context.
* Fixed a bug that meant requesting a review from GitBook Agent that was required by a merge rule could sometimes skip the review but still pass the merge rule check.
* Fixed an issue that meant some SVG images weren’t displaying when a browser requested a jpg or png version of the image.
* We’ve also added support for avif images and a few other unsupported image types.
* Style guide reviews are no longer offered on sites with more than three spaces, to avoid creating an overwhelming number of change requests for large sites.
{% endupdate %}

{% update date="2026-08-21" tags="new-releases,improvements,fixes" %}
## Improvements

* Site creators can add content and structure without site administration access. Give authors access without handing over settings.
* Conditional content works inside table cells and card fields. Adapt a single row or field without duplicating the whole block.
* Site analytics can be filtered and grouped by sign-in state with the new **Authenticated visitor** dimension.
* The Content API supports cross-space links using the `app.gitbook.com` syntax. Link between spaces programmatically.
* Linking a Jira issue to a change request labels the issue and adds a link back to GitBook. Removing the link undoes both changes.
* The OAuth consent screen for a published site’s MCP server has been redesigned. Readers connecting an AI client see a screen that matches your site.
* Published sites expose AI agent detection and robots directives in Markdown. Control what agents can read.
* You can pick a home page for site sections and variants. The actions menu on a site item can edit the navigation item directly.

### Fixes

* Fixed an issue where exact searches couldn’t match long identifiers. Searching for a full function or constant name now finds its page.
* Fixed an issue where a very large space could disappear from regular and AI search. This happened when indexing ran out of memory near completion.
* Fixed an issue where analytics charts combined a day with no traffic into adjacent days. Charts also no longer end on an empty bucket for an in-progress period.
* Fixed an issue where analytics reports opened on a narrowed audience. This silently excluded crawler and agent traffic.
* Fixed an issue where connecting to an authenticated site’s MCP server could return an “Invalid client” error. An in-use OAuth client was cleaned up as expired.
* Fixed an issue where a Git Sync export failed with “A required object was not found in the repository.” This happened when a commit reused a file that export hadn’t regenerated.
* Fixed an issue where the sidebar collapse toggle did nothing in the editor on pages using a background cover.
* Fixed an issue where GitBook Agent replies in Slack, Linear, and GitHub didn’t link the change request it created.
* Fixed an issue where the spacebar was swallowed in the site search bar. The search input also lost focus before hydration finished.
* Fixed an issue where keyboard shortcuts didn’t work on non-QWERTY layouts.
* Fixed an issue where a table-of-contents entry wasn’t highlighted for the active page or section. A page group’s first item could also be cut off after navigating.
{% endupdate %}

{% update date="2026-08-14" tags="new-releases,improvements,fixes" %}
## Import existing docs with GitBook Agent

Bringing existing documentation into GitBook is no longer a one-person job. Point GitBook Agent at a documentation website, and it imports the pages into your current change request. You can also attach files directly, including ZIP archives containing Markdown, HTML, or DOCX.

Imports are shared, not siloed. Everyone with access to the space or change request sees every import, whether they open it after a reload or from another device.

**What’s new:**

* **View imports panel:** See running and past imports at a glance, each with its source and progress. Stop any import from the panel.
* **Ask what an import brought in:** GitBook Agent can tell you exactly what landed: the pages, their titles, and their sources.
* **Safer merges:** Merging is blocked while an import is still writing. A change request can’t be merged with content still missing.

## Organization audit logs for Enterprise, in Beta

Enterprise administrators can review a chronological log of organization activity. Filter it by action, actor, and date. Deep links open individual events.

Site structure and customization changes are recorded alongside other activity. You can trace a published change to the person who made it.

The same data is available through a read API. You can pull audit events into your own tooling.

### Improvements

* Jira issues labeled `gitbook` now sync into GitBook. A labeled issue opens a change request and keeps its content up to date as the issue changes. GitBook posts a comment and backlink to Jira.
* Adaptive content conditions can branch on `visitor.type` (`human` or `agent`). Serve agents a different page version from the one people read.
* The editor warns you when your changes aren’t reaching GitBook. You can recover your work before it’s lost.
* A site context connection that fails to sync names the failure. It states whether you need to fix it or GitBook is retrying.
* Search ranks exact-phrase, page-title, and section-heading matches above looser body matches. The page you name appears first.
* Site analytics can be grouped by day of week and hour of day. See when readers access your docs.

### Fixes

* Fixed an issue where a brief network problem could permanently stop changes from reaching GitBook. Nothing on screen indicated the problem. You had to reload the page to recover, which could lose written content.
* Fixed an issue where live updates could silently stop until you reloaded. After a network drop or waking from sleep, import progress, Git Sync status, and teammate changes could freeze on stale data.
* Fixed an issue that made large pages slow to open and edit. Comment hover state did work proportional to the square of the page’s block count.
* Fixed an issue where large ZIP archive imports could time out partway through. Content the AI enhancer couldn’t process no longer fails the whole import.
* Fixed an issue where import progress restarted instead of counting up. A 20-page archive could show “1 out of 10,” climb to “10 out of 10,” then restart.
* Fixed an issue where updating or merging an old change request could export a page outside the configured repository folder. This could break links to that page.
* Fixed an issue where links to API reference pages generated from an OpenAPI spec broke after Git Sync in spaces with more than one spec.
* Fixed an issue where renaming content from within a site renamed the underlying space. The site name now updates as expected.
* Fixed an issue where submitting a review left the reviewers list unchanged until reload. **Submit review** now shows whether you’ve approved or requested changes.
* Fixed an issue where you couldn’t click the comment button on an Expandable block.
* Fixed an issue where page-level search results linked to a section anchor instead of the page top.
* Fixed an issue where text was unreadable on pages with background covers in Firefox and iOS Safari.
{% endupdate %}

{% update date="2026-08-06" tags="new-releases,improvements,fixes" %}
## One-click MCP connectors and a redesigned Developer tools screen

Connect your site’s MCP server to an AI client in one click. The redesigned **Developer tools** screen puts MCP first.

Its tabs are linkable and persist after refresh. MCP also has a direct link in the organization sidebar.

<figure><img src=".gitbook/assets/Developer tools@2x.png" alt="The developer tools screen"><figcaption></figcaption></figure>

## A more capable Content API

The Content API gives you more control when creating and linking pages. Set a page’s slug when you create it, and use temporary refs to link pages before they exist.

* The creation response now returns a page’s full content and metadata which supports round-trip workflows.
* The new `insert_files` action adds images through the API. Use a URL or inline base64 content.
* The API also accepts `.md` and `.mdx` slugs, relaxes page title requirements, and adds a compatibility flag. The flag protects existing workflows from future changes.

### Improvements

* Cancel or reactivate your subscription from the billing page. Cancellations take effect after your longest-running billing item ends.
* Give a button a select action in the editor. Choose an available slug or enter your own value.
* Integration blocks work inside Hint blocks. Add live integration content to a callout.
* The Broken URLs report groups every URL variant into one row. This includes query strings, fragments, trailing slashes, and share links. Embed views no longer appear.
* Git Sync configuration shows connected repository details. Confirm the repository before you save.
* Search indexing is faster and more reliable for very large spaces. This includes pages that previously exhausted the indexer’s memory.
* Published sites load less JavaScript up front. The syntax highlighter is split out, and Mermaid diagrams load lazily.
* GitHub exports check file sizes before export. Files over GitHub’s 100 MiB limit point to Git LFS.
* Bulk email invites are limited to 10 at a time. The dialog guides larger imports and clarifies SSO restrictions.
* Crawlers can’t access your site’s ask endpoint. Your crawl budget focuses on your pages.
* Visitor tokens revalidate without a redirect. Readers stay on the same page on authenticated sites.
{% endupdate %}

{% update date="2026-07-29" tags="new-releases,improvements" %}
## Your docs can now collect feedback from readers and AI agents

<figure><img src=".gitbook/assets/assistant-feedback@2x.png" alt="A screenshot showing GitBook Assistant offering to leave page feedback for a user"><figcaption></figcaption></figure>

When page feedback is enabled, GitBook Assistant can submit it on a reader’s behalf. If a reader seems frustrated or reports a page problem, the Assistant can offer to log their feedback. This keeps feedback from getting lost when the conversation ends.

AI agents browsing your site can submit agent feedback. Published-site MCP servers include a `sendFeedback` tool for reporting unclear, outdated, or missing content. Agent feedback identifies issues the agent finds while working through your docs.

Both types of feedback appear on in your [site’s analytics](../documentation/analytics/insights/) under page feedback.

{% hint style="info" %}
This feature is rolling out slowly across GitBook organizations. If you don’t see it yet, it isn’t enabled for your organization.
{% endhint %}

## Ask questions through your site’s MCP server

Published-site MCP servers (with AI enabled) now also include an `askQuestion` tool that AI agents can use to ask questions about your documentation and get grounded answers back. It complements the `?ask=` query parameter that markdown routes have supported for a while, and supports the same `goal` property — so agents can tell GitBook what they’re ultimately trying to accomplish and get answers tailored to that goal.

## Custom instructions for GitBook Assistant

Site admins can now give the AI Assistant custom instructions from **Customization → AI Assistant**. You can set the Assistant’s tone of voice, and add product-specific knowledge and terminology so that it consistently matches your wider style.

This means you can refine the tone and knowledge of the Assistant — but these instructions will never override the Assistant’s scope boundaries or guardrails.

### Improvements

* When you use a Slack channel for support, GitBook Assistant now replies directly to the customer with its answer, rather than showing its thinking along the way.
* You can now queue messages to send to the Assistant while it’s still answering. Queued messages appear at the bottom of the screen — where you can clear them if you change your mind — and are sent automatically once the Assistant finishes its current reply.
* You can now attach any type of file to GitBook Agent — Markdown, Word documents and more — so you can hand it reference material in whatever format you have.

### Fixes

* Fixed a bug that meant disabled or removed organization members could still be requested as reviewers on a change request.
* Fixed an issue that meant you couldn’t comment on the title of an expandable block, only the text inside it.
* Change requests with conflicts now explain why the **Changes** tab is unavailable instead of silently returning to the **Overview** tab.
{% endupdate %}

{% update date="2026-07-27" tags="new-releases" %}
## Meet the GitBook CLI

The new [GitBook CLI](../documentation/docs-as-code/gitbook-cli.md) (`@gitbook/cli`) brings your GitBook content and organizations to your terminal.

It wraps the GitBook API as a set of commands, so you can list organizations, inspect spaces and pages, ask questions against your docs, and build and publish integrations — all without leaving the shell.

And it’s built for agentic workflows as much as human ones. Machine-readable `--json` output and a predictable command structure make it easy for AI coding agents like Claude Code, Codex, and Cursor to run commands, parse the results, and chain them together as part of a larger task.

Install it globally with `npm install @gitbook/cli -g`, then run `gitbook login` to get started — or head to [the CLI docs](../documentation/docs-as-code/gitbook-cli.md) for the full guide.
{% endupdate %}

{% update date="2026-07-24" tags="new-releases,improvements" %}
## A more powerful page cover system

We’ve added two new options that make page covers a much richer design tool for your docs site.

<div data-with-frame="true"><figure><img src=".gitbook/assets/CleanShot 2026-07-29 at 14.09.07.png" alt=""><figcaption></figcaption></figure></div>

First, you can now set a page cover to display as a background image behind your content — with control over the color of the text displayed on top. That means your header can act more like a background for the top of your page.

We’ve also added the option to enable a radial mask on your page cover, creating a seamless transition from the header into your content.

Combined with the existing positioning and cover height controls, these options add up to a powerful system for enriching your pages.

### Improvements

* If you set a tint color that is very light (or very dark in dark mode), we’ll now use it as your site’s background — giving you a nice off-white background instead of the default light gray.
* You can now choose the size of buttons and inputs on your docs site. The default (large) stays the same, but you can make them smaller — especially useful if you want to fit more recommended questions on a single row.
* When readers navigate between sections on your published site, the table of contents now shows a handy back button so they can jump straight back to the section they were browsing.
* Prompt blocks now support an expanded mode, giving your prompts more room on the page.
* GitBook Agent will now bias more toward action, and will always be explicit if it’s waiting for user input.

### Fixes

* Fixed an issue that meant you wouldn’t see any progress when requesting a review from GitBook Agent. You’ll now see its work in the Agent window while it reviews.
* Fixed an issue that meant the GitBook Agent button didn’t appear when viewing a change request from the change request list.
* Fixed a crash on the change request screen that could happen when a contributor account was deleted, a linked Jira issue couldn’t be loaded, or a page diff failed to render.
* Fixed an issue that meant a space’s History list wouldn’t show page or computed content changes.
* Viewing an unchanged page in a split diff no longer renders the same content twice — the right-hand column now shows “This page did not change” instead.
* Fixed an issue in the change request overview that showed same-page heading links as broken.
* Fixed an issue with diff view that meant changes to a nested page didn’t show the page as being edited within a change request.
* Fixed an issue where Agent would intend to link to a page but wouldn’t include the URL because it was from a docs site that isn’t publicly visible. Now the Agent explains that it’s not accessible.
* File imports with no importable Markdown, HTML or docx files now fail with a clear error message.
{% endupdate %}

{% update date="2026-07-23" tags="new-releases" %}
## Meet the sites-first GitBook

{% embed url="https://www.youtube.com/watch?v=NkPKKhDFUgU" %}

We’ve redesigned the GitBook app around what you actually ship: your docs sites.

You now start at your organization **Home**, and each site’s content, structure, settings, and tools live together in one sidebar. Content in a site lives in [sections](../documentation/manage-your-site/site-structure/site-sections.md) — what you knew as spaces, now part of their site — organized into groups when your docs grow. And the new [All content ](../documentation/create-content/content-structure/all-content.md)screen gives you one place to find everything in your organization, including content that isn’t part of a site yet.

If your organization hasn’t made the switch yet, enable the new experience in the app. Your content, sites, and settings come with you exactly as they are.

Read about [what’s changed](/broken/spaces/NkEGS7hzeqa35sMXQZ4X/pages/opU0gcQWR28qAZOtB7JN), or jump into the [quickstart](../documentation/getting-started/quickstart.md) to learn more.
{% endupdate %}

{% update date="2026-07-21" tags="new-releases" %}
## Introducing style guides

You can now create a [style guide](../documentation/create-content/styleguide/) for your docs: a dedicated space for your team’s writing rules that GitBook Agent enforces whenever it writes, edits, or reviews content.

Start from the Starter, Google, or Microsoft template, import a guide you already have, or share one style guide across your sites. When content drifts from your rules, the Agent flags the exact rule it breaks and suggests a ready-to-paste fix. You can also request a full style guide review right from a change request.

Style guides are rolling out gradually in early access. [Learn more in the style guide docs](../documentation/create-content/styleguide/).
{% endupdate %}

{% update date="2026-07-17" tags="new-releases,improvements,fixes" %}
## GitBook Agent: broader context and hidden-page editing

GitBook Agent can now read other spaces and your site’s structure while it works, so its suggestions stay consistent with the rest of your docs. It can also create and edit hidden pages directly, without you needing to unhide them first.

## New connections for HubSpot, Front and more

You can now connect Freshdesk, Front, HubSpot, and Zoho Desk as context sources, so GitBook can ingest your completed support tickets alongside your existing docs, and suggest improvements based on customer conversations.

### **Improvements**

* Change requests now show reviewers directly in the sidebar and surface linked Jira issue status — so you can track review progress without leaving the page.
* You can now create a link with Cmd+K even when no text is selected, making it faster to add a url on the fly
* You can now use a carousel layout for card tables, helping you present grouped content in a more compact view.
* Page cover backgrounds now support masks, giving you the option to customize how your cover images are cropped and shaped.
* You can now open your site directly from the left nav, giving you a faster way to jump straight to the live page.
* We’ve optimized Git Sync to handle larger commits without timing out, so bigger changes sync reliably.
* You can now skip the onboarding walkthrough, letting you jump directly into your new docs if you’re keen to get moving.

### **Fixes**

* Fixed an issue that meant copying a page could drop its sub-pages’ content.
* Fixed an issue that showed the wrong diff when updating a change request.
* Fixed an issue that meant Git Sync would skip imports when a project directory started with a leading slash.
* Fixed an issue that meant relative links and Git-style markdown links didn’t resolve correctly through the content API.
* Fixed an issue that could crash the editor when turning content into a link.
* Fixed an issue that caused the link palette to hang on sites with many spaces.
* Fixed an issue that could leave the GitBook Agent stuck or cause it to lose messages.
* Fixed an issue that could leave some users missing site permissions after an update.
* Fixed an issue where search results over-favored the current space.
* Fixed an issue that allowed deleting a space that was still in use as a styleguide.
* Fixed a security issue that could allow server-side request forgery (SSRF) through the OpenAPI spec importer.
* Fixed an issue that could prevent the GitBook Agent from correctly checking site access permissions.
{% endupdate %}

{% update date="2026-07-08" tags="new-releases" %}
## Introducing GitBook MCP <a href="#gitbook-mcp" id="gitbook-mcp"></a>

<div data-with-frame="true"><figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FE1x6r1vIerg6wzfhkbla%2FMCP.png?alt=media&#x26;token=44ed227d-2ba7-4242-aeb3-0f5bd78d477f" alt=""><figcaption></figcaption></figure></div>

GitBook MCP gives AI agents tools to work across your GitBook content and workflows. Use Claude Code, Codex, Cursor, or another MCP client to create sites.

Agents can draft content, edit pages, open change requests, and restructure your docs.

<a href="../documentation/docs-as-code/gitbook-mcp.md" class="button primary">Discover the GitBook MCP</a>
{% endupdate %}

{% update date="2026-07-07" tags="new-releases,improvements,fixes" %}
## Private agent conversations

Agent conversations in change requests can now be marked private, so work-in-progress discussions stay visible only to the people who need to see them.

## Team management in site members

You can now manage teams and apply team-level role overrides directly from the site members screen, so access control for a specific site doesn’t require switching to org-level settings.

## Git LFS support for Git Sync

Git Sync now supports Git Large File Storage (LFS), so repositories that use LFS for binary assets or large files can sync with GitBook without manual workarounds.

### Improvements

* You can now select several paragraphs and convert them all into a list at once from the “Turn into…” palette — so restructuring a section into bullets no longer means formatting each line individually.
* We’ve streamlined the Git Sync provider connection step, reducing the number of screens you move through when connecting a new provider — so setup is quicker and easier to follow.
* When a Git Sync fails, the sync step is now shown in the UI so you can see exactly where the failure occurred.
* Pending editor changes are now always saved when you navigate away, so no edits are silently lost when leaving a page.
* The GitBook Agent floating panel is now hidden on overlay and modal screens, so it no longer obscures content when you’re in a dialog.
* The Ask AI page action is now hidden when page actions are disabled, so the UI stays consistent with your page configuration.
* GitBook emails have been updated with refreshed branding.
* AI answers no longer wrap internal page links in inline code formatting, so links render correctly and are clickable.

### Fixes

* Fixed an issue that meant the AI agent panel on the change request screen could get stuck in a loading state.
* Fixed a bug that meant the `/changes` API endpoints were computing diffs against the wrong base revision, causing some changes to appear missing or duplicated.
* Fixed an issue that meant AI-generated record titles were being incorrectly stripped of formatting, producing malformed output.
* Fixed an issue that meant the floating diff navigator showed an incorrect count of changed blocks.
* Fixed a bug that meant computed content was not being dereferenced properly, causing stale content to appear in some views.
* Fixed an issue that meant OAuth redirect URI matching was too strict, rejecting valid sub-path redirects from verified clients.
* Fixed a bug that meant spaces without an active installation were sometimes shown with a success status.
* Fixed an issue that meant `.git` was not being appended correctly to repository URLs during Git Sync operations.
* Fixed a bug that meant the Ask AI queries CSV export failed to download.
* Fixed an issue that meant GitBook agents could not loop correctly across multi-step workflows.
* Fixed a bug that meant anchor content references were not resolving correctly in some page configurations.
* Fixed an issue that meant the OAuth consent screen displayed a loading skeleton instead of the consent form in some flows.
{% endupdate %}

{% update date="2026-06-30" tags="new-releases,improvements,fixes" %}
## Faster change request reviews with improved diff navigation

Reviewing a change request with many edits is faster with the new floating diff navigator. You can now skip directly to the next or previous changed section without scrolling through unchanged content, so nothing gets missed in a long review. The change request overview now also supports split-diff view, showing the before and after of each edit side by side.

Toggle it on to compare original and revised text at a glance — useful when reviewing prose-heavy changes where inline highlights alone aren’t enough.

## AI-generated change request titles and descriptions

You can now let GitBook name and describe your change request for you. When you open a new CR, the docs agent reads your changes and proposes a title and a short description — so you spend less time on housekeeping and more time on the content itself. You can edit either field before submitting.

### Improvements

* Admins can now send invitations at both org and site levels from a single dialog, eliminating the need to repeat the invite workflow for each scope.
* The OAuth consent screen has been refined so permissions are clearer and easier to confirm when granting access.
* Change requests now open directly on the Changes tab by default, putting you in review mode immediately instead of the editor.
* The copy URL button always appears next to the page title, so you can grab a link anytime without hovering or opening a menu.
* The sidesheet now stays open after you duplicate a page, preserving your context and workflow without losing your place.
* Member management and invitations are now handled from the site context, so you can manage access to a specific site without switching to org-level settings.
* Findings linked to a site now automatically mark as done when all their associated change requests have been merged, keeping your findings list accurate without manual cleanup.
* Agent review status is now visible in the CR reviewers list, so you can see at a glance whether the agent has completed its review.

### Fixes

* Fixed a bug that meant the agent silently skipped reordered blocks instead of applying them, so content reordering now takes effect correctly.
* Fixed a bug that meant an agent was silently removed from a change request when it was explicitly added as a reviewer — agents requested as reviewers now stay assigned.
* Fixed a bug that meant inserting a page failed silently when the target location was a computed page.
* Fixed a visual bug in the table of contents where a computed group tag was rendered incorrectly.
* Fixed an issue that meant toggling draft mode on a single variant section left the UI out of sync with the actual state.
{% endupdate %}

{% update date="2026-06-23" tags="new-releases,improvements,fixes" %}
## Update change request content via the API

<figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FaZQO3psoVQOYk2C7vFSO%2Fupdate-change-request-api%402x.png?alt=media&#x26;token=1c724d3d-cd9e-44e6-874a-bb23b6150ce3" alt="A screenshot showing the GitBook API endpoint to update the content of a change request"><figcaption></figcaption></figure>

Use the GitBook API to update page content in a change request. You can send content as Markdown or in GitBook document format, including internal page links. Once submitted, your team can review and merge the changes directly in GitBook — making it easy to automate documentation updates from CI/CD pipelines, scripts, or other external tools.\
\
Right now the API supports `update_page`, with more operations coming soon. Check out our [API reference](https://app.gitbook.com/s/2SyQSbIa1iYS7z6Dx5di/gitbook-api) to get started.

## GitBook Agent can ask multiple-choice questions in change requests

When GitBook Agent needs a decision while working in a change request, it can now ask you a question with clickable options. You can pick an option or type your own reply.

### Improvements

* You can now click the page pill in the GitBook Agent panel to remove the current page from its context — so you can ask the Agent things unrelated to the page you’re viewing.

### Fixes

* Improved table diffs so newly added columns are highlighted clearly and aligned correctly in split view.
* Checkboxes inside menus no longer close the menu when toggled, so multi-select is functional.
* Opening a change request from the change requests overview no longer crashes with a “Something went wrong” error.
{% endupdate %}

{% update date="2026-06-16" tags="new-releases,fixes,improvements" %}
## Multiple AI chats per change request

<figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FGlET4CXGeTWzZE1PsTnO%2Fmultiple-ai-chats%402x.png?alt=media&#x26;token=8c04bfd3-d932-467f-9050-b02ad352464c" alt="A screenshot showing the ‘New chat’ button in GitBook Agent"><figcaption></figcaption></figure>

You can now have multiple conversations with GitBook Agent inside a single change request. Create new chats, switch between them from the title dropdown (grouped by recency), and rename or delete them. Each chat keeps its own history and gets an auto-generated title — so you can keep separate threads for different tasks within the same change request.

## Mermaid diagrams: fullscreen view and improved controls

Mermaid diagrams can now be opened in a fullscreen view, making large diagrams easier to read and explore with zoom and pan. We’ve also redesigned the diagram controls into a cleaner, more compact toolbar.

## OpenAPI: one operation per page

When inserting an OpenAPI spec, you can now split it so each API operation gets its own dedicated page. This gives readers a cleaner, more focused view of each endpoint.

### Improvements

* You can now paste or drag & drop images and files directly into the GitBook Agent’s input — so you can share screenshots, diagrams, or reference files.
* We’ve added on-page search for tables and cards. Large tables and card blocks on your published site now automatically include a search bar, so your readers can filter records to find what they need faster.
* You can now export the user questions listed in AI insights to CSV — useful for sharing data with your team or analyzing question patterns outside of GitBook.
* You can now reorder page actions — including “Ask assistant” — with drag-and-drop in site customization, instead of relying on a fixed order.
* The Assistant now has a tool to open a page directly for your docs visitors during a conversation.
* The Agent now shows a live indicator of what it’s currently working on (thinking, searching, reading, editing…), so it’s always clear when it’s active.
* The Git Sync entry point is now always visible for space admins, so you can find and set up Git Sync without searching through settings.
* When linking a Git-Synced space into a Git-Synced site, you’ll now see a warning across all linking flows to help you catch sync conflicts before they happen.

### Fixes

* Opening a change request that includes reusable content changes no longer shows a “Something went wrong” error page.
* For sites with customized page actions, the PDF download option now stays consistent after a plan upgrade or downgrade.
* The AI Agent could get permanently stuck after hitting an internal error — it now recovers and accepts new messages.
* When editing a link in a table, the current link is now shown and editable instead of starting empty.
* Long link titles in tables now wrap instead of overflowing.
* Pages containing legacy full-width blocks now display as wide in the editor, matching how they already appear on the published site.
* Inline emoji, icon, and link shortcut insertion no longer duplicates text.
* Prevented deleted pages from being viewable outside active diff views.
* Prevented moved/renamed pages from appearing as duplicate deleted entries in diff views.
* Files attached to the Agent are no longer uploaded until you send the message, and the input is locked while sending.
{% endupdate %}

{% update date="2026-06-09" tags="new-releases,improvements,fixes" %}
## GitBook Agent can now work with variables

The Agent can now list, create, and update space and page variables, and insert variable references directly into your content — making it easier to maintain consistency across your docs without manual editing.

## Improved matching in full-text search

Search results are now more forgiving of typos and partial matches. So if you’re close to what you’re looking for, GitBook will find it — even if you don’t get the spelling exactly right.

## Multiple custom merge rules

You can now define multiple custom expression rules in a space’s merge settings, each with its own message that appears when it blocks a merge. So if your team has several conditions that need to be met before content can go live, you can enforce them all in one place.

### Improvements

* Recent search queries and questions are now saved locally and shown in the Search window and Assistant start screen, so you can easily return to them.
* If you’re testing our new and improved interface, you can now toggle the draft property on any section of your site. This means you can work on new content alongside your published docs without it going live until you’re ready — no need to keep it hidden in a separate space or hold it back in a change request.

### Fixes

* Fixed an issue where the image toolbar showed both “Caption” and “Remove caption” at the same time when an image already had a caption.
* Typing “list” in the insert palette now surfaces the more commonly-used ordered and unordered lists before the task list.
* Setting a different tag to display in the table of contents now correctly replaces the previous one.
* Fixed an issue that meant auto-generated content — such as translations and API references — could show outdated content after a Git sync resync.
* Fixed a crash that could occur when viewing the diff of a change request that included a page deleted from the main branch.
* Improved Git Sync export and content indexing performance.
{% endupdate %}

{% update date="2026-06-02" tags="improvements,fixes" %}
## Reusable content diffs in change requests

Changes to reusable content now open in a dedicated modal inside the change request diff view. So if you’re reviewing a change request that touches reusable content, you can see exactly what changed before you merge.

### Improvements

* Stepper blocks can now be inserted inside tabs from the editor.
* Library-level changes — files and reusable content — now appear in the diff view within change requests, so you can see the full picture of what’s changed at a glance.
* Webhook and Slack “docs updated” alerts now include the user(s) who authored the revision via a new `updatedBy` field.
* You can now remove an applied highlight or text color in one click with the new “No color” option in color pickers.
* Version history now shows 25 items, up from 10 — so you have more history to browse when you need it.
* We’ve improved the Developer screen in Settings with examples and a “Coming soon” preview for the MCP server.
* We’ve reworked the Customization navigation and variant override controls, making it easier to browse settings and manage overrides across variants. We’ve also reorganized MCP settings — ingested MCPs are now under Connections, with a dedicated MCP settings page.
* Tags are back in page options.
* You can now right-click the “Open” button on a file block to copy the file’s link address — consistent with behavior in PDF exports and published content.
* We’ve added URL validation across org logos, site favicons, website imports, Git imports, site context-connections, and integration dev-mode tunnels. Requests to internal, private, and cloud-metadata hosts are now blocked.

### Fixes

* Fixed an issue that meant pages with a tabs block would scroll sideways.
* Fixed an issue that meant redirects with a `+` in the source path (e.g. `/c-c++`) were rejected when added manually or imported via CSV.
* Fixed an issue that meant the `@` mention menu would glitch and become impossible to select from during collaborative editing.
* Customization previews now use current light/dark styling instead of outdated dark mode colors.
* Fixed an issue that meant the focus ring was clipped on the “Link title” input.
* Fixed an issue that meant links to API reference and computed content pages would break after a GitHub sync.
* Fixed an issue that meant the text formatting toolbar didn’t appear correctly when editing inside annotation bodies and popovers.
* Fixed an issue that meant using the formatting toolbar while editing inside a dialog (e.g. the table editor) would close the dialog.
* Fixed an issue that meant Font Awesome icons were being clipped in the editor.
* Fixed an issue that meant comment links in email notifications weren’t working correctly.
* Fixed an issue that meant identical changes across different change requests or revisions were flagged as merge conflicts.
* Fixed an issue that meant pasting from Google Docs would fail to insert images correctly.
{% endupdate %}

{% update date="2026-05-27" tags="new-releases,improvements,fixes" %}
## Improved GitBook Agent inside the editor

You can now invoke [GitBook Agent](../documentation/gitbook-agent/overview.md) directly from the editor using a new floating panel — no need to switch to the sidebar. Spot something that needs updating? The Agent handles it inline, right where you’re working.

<div data-with-frame="true"><figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2F0ej9dO5YPROpwko3s45u%2Fagentineditor.gif?alt=media&#x26;token=0de6dc45-8e84-4d60-b388-7172b21c0f31" alt="A GitBook editor showing a documentation page titled &#x22;System Performance Monitoring.&#x22; In the bottom-right corner, a &#x22;GitBook Agent&#x22; button is visible, demonstrating the new inline Agent access point within the editor."><figcaption><p>The new Agent button appears in the bottom-right corner of the editor, ready to help without breaking your flow.</p></figcaption></figure></div>

We’ve also combined the Ask AI and Agent experiences into one. When you select text, the Agent is available right from the format toolbar. And on every change request, the Agent now automatically is added as a reviewer — checking your docs against your existing content with no manual setup needed.

{% hint style="success" %}
Free users can now try the Agent too, with a soft weekly limit that resets automatically.
{% endhint %}

## Filter update blocks by tag on your published site

If you’re using update blocks with tags to build a changelog, your site visitors can now filter updates by tag. This makes it easy for readers to find the type of update they’re looking for — whether that’s new releases, improvements, or fixes.

### Improvements

* Expandable blocks now support anchor links, so you can link directly to a specific expandable section on your page.
* We’ve improved the ‘Target link’ experience in table and card blocks with a new edit dialog and a visit action, making it easier to set and follow links.
* Column layout changes now appear in the diff view within change requests, so you can see structural changes at a glance.

### Fixes

* Fixed an issue where the version history showed a **Load more** button even when there were no older revisions to load.
* Fixed an issue where a space was not refreshed after a Git Sync import.
* Fixed a layout shift where page content would jump horizontally when the outline panel appeared or disappeared.
* Fixed an issue where requesting an Agent review on a change request wouldn’t notify all assigned users.
* Fixed the translate selection menu in the Agent palette.
* Fixed an issue where clicking links and mentions inside a change request description didn’t work.
{% endupdate %}

{% update date="2026-05-19" tags="new-releases,improvements,fixes" %}
## Integration blocks inside reusable content

You can now embed [integration blocks](../documentation/create-content/blocks/) directly inside reusable content. Content powered by integrations — like embedded diagrams, videos, or third-party widgets — can now be reused across spaces just like any other reusable block.

### Improvements

* You can now filter [AI insights](../documentation/analytics/insights/ai-insights.md) questions by channel type, so you can understand where readers are getting stuck across different sources. This is available for teams with the Ultimate plan.
* You can now set a GitHub repository URL as one of your site’s social accounts, appearing in your site’s header and footer alongside other social links.
* We’ve improved the speed of merging and updating change requests, especially for larger organizations.
* Diff blocks in change requests now have a tinted background and left border, making it easier to scan added, removed, and modified content at a glance.
* You’ll notice improved AI translation accuracy — translations should now be more faithful to the original phrasing.
* Changes to page options are now shown in the diff view within change requests.
* The Mermaid diagram block now uses a clearer, updated icon.

### Fixes

* Fixed an issue where larger change requests could fail when merging.
* Fixed an issue where the URL input showed the preview URL instead of the public URL for your site.
* Fixed a bug where removing the last child block inside a parent block would delete the parent block entirely.
* Fixed an issue where computed content was not resolving synchronously, which could cause stale or missing content on published pages.
* Fixed an issue where headings inside steppers and other custom blocks were downgraded by one level after a Git Sync roundtrip — a Heading 2 now stays a Heading 2.
* Fixed sites list cards keyboard navigation.
{% endupdate %}

{% update date="2026-05-12" tags="new-releases,improvements,fixes" %}
## Diff-style highlighting in code blocks

You can now mark lines in code blocks as added or removed using inline markers. Added lines render with a green highlight and removed lines render with a red highlight on your published page — and the markers themselves are hidden from readers, so your code stays clean.

This is ideal for tutorials, migration guides, or any documentation where you need to show what changed in a code snippet.

### Improvements

* Redesigned the versions comparison view to make it easier to compare changes across different revisions of your content.

### Fixes

* Fixed a memory and CPU leak that could occur when observing document changes in the editor.
* Fixed an issue with image parsing that caused images with specified dimensions to render incorrectly.
* Fixed site preview for unpublished sites that only have draft content.
* Fixed diff change indicators being misaligned on list items — they now always appear at the same horizontal position regardless of nesting depth.
{% endupdate %}

{% update date="2026-05-07" tags="new-releases,improvements,fixes" %}
## An update to site permissions and inheritance

We [recently](./#site-level-permissions) released site-level permissions, to make it easier to manage permissions for all of your content in a site. With this release, we’re tweaking the way those permissions are inherited to make them simpler and easier to manage.

For content linked to a site, site-level permissions now take precedence over permissions inherited from the organization or parent collection. That means a site can both grant access to a space that might otherwise be hidden by its parent collection’s permissions, and restrict access to a space that would otherwise be visible through inherited organization or collection-level permissions.

As always, space-level overrides for individual users and teams remain the most authoritative permissions, so will override any collection, organization or site-level settings.

### Improvements

* We’ve simplified the page width options in docs pages so you can now only apply full-width to an entire page — you can no longer apply the option to individual blocks. This makes pages more predictable and easier to scan. Wide mode gives code blocks, table blocks, embedded content and other data-heavy blocks more room, while keeping text at a comfortable reading width.
* We’ve added a new, compact ‘On this page’ section for narrower screens. The menu shows as lines on the right of your page, and hovering over it shows the full page content list.
* If you change a page title, that change is now properly listed in the diff view and overview in the change request, making it easier to see what changed on a page.

### Fixes

* OpenAPI pages now clearly indicate when wide layout is required, and will not allow you to switch to default width to avoid visual errors on published docs pages.
* Fixed an issue that prevented you from embedding integrations directly into update blocks.
* Fixed an issue that meant the **Page Options** menu might stay open even after leaving edit mode on a page.
* Fixed an issue that caused API pages to sometimes show outdated content after the OpenAPI spec file was updated. Now the pages will update automatically as expected.
* Fixed a bug that was removing inline icon colors when content was synced to GitHub. Setting an icon color, syncing, and pulling back now preserves the color instead of falling back to the default.
* Fixed a bug that could cause the redirects page to endlessly load when many redirects point to site pages.
* Spaces that are linked to multiple docs sites now show previews, editor styling and adaptive content using the correct site, rather than defaulting to the first linked site.
* Fixed a bug that showed old email addresses on the member list even after switching the organization’s primary Google Workspace domain for SSO.
* Fixed an issue with links inside reusable content showing as broken in the editor when the reusable content is embedded in another space.
* Fixed an issue that meant Chinese Markdown footnotes were not properly rendering.
{% endupdate %}

{% update date="2026-04-28" tags="new-releases,improvements,fixes" %}
## Faster site search, with better results

{% embed url="https://youtu.be/7OFbfsTHyjw?autoplay=1" %}

You’ll notice some major improvements to search on your docs site starting today. Here’s a quick overview of what’s new:

* **Instant results** – Results are served immediately from a local index, then updated with remote results as they come in, meaning everything feels faster.
* **More relevant results** – We’ve updated the matching algorithm so your site visitors get more accurate results at the top of the results panel.
* **Compact design** – The new search shows one result per page match. The most relevant section match is shown below the page title, instead of showing multiple sections per result.
* **Fixed ‘Ask’ bar** – We’ve moved the ‘Ask AI’ option to a consistent position at the bottom of the results list, rather than being mixed in with the search results.
* **Optimized for mobile** – The new search opens as a side sheet to provide more room for results on smaller screens.

## Text, background, tag, and tint color improvements

<figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2F7Fha5euZBLmGemyMMtVy%2Fimproved-colors%402x.png?alt=media&#x26;token=f140f723-c051-49d6-9c14-71c1986af415" alt=""><figcaption></figcaption></figure>

With this release, we’ve expanded the color palette from six set colors to nine themed colors — adding new options for pink, violet and cyan. All nine colors include great light/dark mode support.

We’ve also improved the way the editor handles semantic colors inherited from the content’s site. And there’s a new ‘tint’ option that will match your site’s tint color, if you’ve set one.

Most importantly, we’ve improved the readability and accessibility of all the editor’s colors, to make your content more accessible for all users.

### Improvements

* Comment popovers will now appear in better positions when there’s little room available on the screen, and will resize to fit the available space before repositioning. And if it doesn’t have enough space to the side, the popover will reposition below the comment button to obscure less of your page content.
* Comments now also show a draft indicator when you’ve started a comment but haven’t submitted it.
* We’ve improved the way that site analytics detects site visits from Claude, Claude Code and Gemini, to make it easier for you to see if any of these AI agents have visited your site to ingest its content.
* We’ve tweaked the way that site logos appear at the top of your docs site to add some padding and make it look better on the page. If you previously added padding to the image file manually before uploading it, you might want to update your logo with an SVG file, which will automatically scale to the perfect height.

### Fixes

* Fixed some confusing language in change requests when merge rules showed as failing incorrectly, or were non-blocking to the merge.
{% endupdate %}

{% update date="2026-04-24" tags="new-releases" %}
## Introducing channels: Integrate GitBook Assistant and GitBook Agent into other tools

Today we’re introducing [channels](../documentation/gitbook-agent/channels.md) — a new way to bring the power of [GitBook Assistant](../documentation/ai-for-your-readers/gitbook-ai-assistant.md) and [GitBook Agent](https://app.gitbook.com/s/NkEGS7hzeqa35sMXQZ4X/gitbook-agent) into other tools and workflows.

You can now connect Slack, GitHub and Linear as channels to your GitBook site. Once set up, channels can work in two ways: for support, and for collaboration.

### Channels for support

{% embed url="https://youtu.be/sbDvxsQB5ls?" %}

When you connect a channel to your GitBook site for support, anyone can tag **@gitbook** and ask a question. GitBook Assistant will answer based on information from your docs (and any [connections](./#connections-give-the-assistant-a-full-picture) you’ve set up).

This way, channels help you ground your conversations in the truth of your docs, and answer questions before they become tickets.

### Channels for collaboration

{% embed url="https://youtu.be/rW9Hi-JS0Y0" %}

With a channel connected to your GitBook site for collaboration, tagging **@gitbook** will call GitBook Agent. You can give it instructions and the Agent will use the context of the thread, pull request or ticket to create a change request based on your prompt, ready for you to review in the GitBook app.

When GitBook Agent works from Slack, GitHub, or Linear, it automatically links the change request to the originating thread, issue, or pull request for extra context.

Channels are available today for all sites using the [Ultimate site plan](https://www.gitbook.com/pricing). Head to your site’s **Settings** page and open the **Channels** section to get started.
{% endupdate %}

{% update date="2026-04-17" tags="new-releases,improvements,fixes" %}
## GitBook Assistant’s answers are now more elaborative and creative

<figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2F8M8Rqu5dogYZzRuvR7cD%2FGitBook-assistant%402x.png?alt=media&#x26;token=ffddc161-ff8a-4b6f-86f9-53b015a1fd00" alt=""><figcaption></figcaption></figure>

We’ve tweaked the way GitBook Assistant responds to user questions. They’ll now offer more detail and be more creative — elaborating on information and offering step-by-step guides where relevant.

We’ve also improved the way localized versions of your site handle the ‘recommended questions’ that appear in GitBook AI search, so they now appear in the site’s chosen language.

## Collapsible page groups

You can now collapse and expand page groups within the table of contents in both the GitBook app and your published docs site. Users can use the chevron to the right of the page group title to collapse or expand them to save space in the sidebar by reducing section that aren’t relevant to their current tasks.

### Improvements

* You can now switch between tabs within a tab block using the tab key on your keyboard. We said tab too many times and it’s lost all meaning.
* If you invite someone by email using the Share modal, it now shows an error message in the modal if the email address wasn’t valid so you can try it again.
* We’ve improved the way that AI translations handle the glossary, so that it only provides glossary entries relevant to terms within the text. This makes the glossary more strict, with an aim of matching and translating exact terms without changing the wording — almost like find & replace.
* When you click **Add new…** at the top of the table of contents, your new page is now positioned relative to the currently selected page — rather than at the bottom of the table of contents.
* We’ve improved the archiving and unarchiving experience for change requests. You can now archive or unarchive a change request from the **Actions button** <picture><source srcset="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2F5kiMOUnL9YUFIJPE7EJ6%2Factions-horizontal%20-%20dark.svg?alt=media&#x26;token=473a34af-fc8d-4c65-b9c7-9b328e711a71" media="(prefers-color-scheme: dark)"><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FLYvwcuqE8ObZh2wuQs9V%2Factions-horizontal.svg?alt=media&#x26;token=039dd987-47c3-4cd8-8d67-7a39787e594d" alt=""></picture> with a confirmation modal that lets you undo the action quickly if needed.
* You can now quickly restore pages that you’ve deleted within a change request using the new **Restore deleted page** page action, accessible in the **Changes** tab.
* When viewing a comment in the GitBook editor, clicking a different comment now opens up the second comment and closes the open comment popover, rather than needing a second click.

### Fixes

* Fixed an issue where unchanged pages in a change request would be incorrectly marked as edited in the **Changes** tab.
* Fixed the prompt for important content with GitBook Agent so that it correctly migrates code blocks with captions.
* Fixed a bug that meant members with Creator permissions couldn’t create a new docs site.
* Fixed an issue that meant you could add an absolute link to a GitBook page that wasn’t published as part of the same site — which wouldn’t work for external users.
* Fixed an issue that meant pages in an updated change request could sometimes still be marked as having conflicts after resolving all conflicts.
* Fixed a bug that meant assets imported via Git Sync could sometimes appear multiple times in your GitBook space.
* Fixed an issue with dragging and dropping images from the Library that meant it would sometimes be added to the current selection rather than where it was dropped.
{% endupdate %}

{% update date="2026-04-10" tags="new-releases,improvements,fixes" %}
## Page tag improvements

<figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FLM0lZ9O13GC1q2eI0wOL%2Ftag-improvements.png?alt=media&#x26;token=74b27fc8-124f-4e16-9da0-db5480c12bad" alt=""><figcaption></figcaption></figure>

This release makes it easier to add and manage tags on your pages in GitBook.

When you want to add a page tag, you can now simply click the + at the top of the page. If your page already has tags, you can click one to see the option to remove it or view it in the Library.

To see more tag options, you can click the **Tags** button that appears when you hover over the page title. In the menu that opens you can search for or create a tag, see the tag options, and add tags quickly.

### Improvements

* We’ve added support for conditional MCP servers — meaning sites using adaptive content and authentication can still offer an MCP server for the content of the site to its users.
* Update blocks and stepper blocks now support anchor links, so you can now link to a specific update in a longer changelog by its date, or individual headings within an update or stepper.
* You can now view the **Library** tab in the table of contents even when the editor is in read-only mode, so you can browse (but not edit) files, reusable content and more if edits in a space are locked.
* We’ve improver the performance of the new Insights screen to make it smoother and faster to browse your AI insights.

### Fixes

* Fixed an issue that meant pages that had a modified slug in the main content could be shown incorrectly in the **Changes** tab within change requests.
* Fixed a bug that meant the dialog that appears after publishing a site would be empty in certain conditions. Now it’ll show the success message and links to the site as expected.
* Fixed a bug that was causing an ‘Access denied’ message to appear incorrectly on content for which users have access permissions.
{% endupdate %}

{% update date="2026-03-31" tags="new-releases" %}
## AI insights: Identify opportunities for improvement in your docs

<figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2Fmji0hAPzGxdBGZHt2muo%2Fai-insights%402x.png?alt=media&#x26;token=9c1609c7-f412-4dcb-a2f2-ec221a580c7d" alt=""><figcaption></figcaption></figure>

With the new [AI insights dashboard](../documentation/analytics/insights/ai-insights.md), you can track which topics users ask about most, how many responses led to a real solution, and where the gaps are.

Questions are grouped by topic so you can spot patterns quickly, and you can drill into specific conversations to understand the full picture.

Most usefully, you get a clear, prioritized view of exactly where your docs are falling short — and a backlog your team can act on.

## Connections: give the Assistant a full picture

<figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FeNugXVTlLes3KZjn9WqO%2Fassistant-connections%402x.png?alt=media&#x26;token=3f90bf64-494c-4211-b4b4-faae5bd9c50d" alt=""><figcaption></figcaption></figure>

GitBook Assistant is already trained on your docs. And now, with [Connections](../documentation/ai-for-your-readers/connections.md), you can pull in external sources too — such as video tutorials and community discussions. So the Assistant has the same context that your best support engineer has, including surrounding knowledge outside your docs.

That means better answers, more relevant suggestions and faster solutions for your end-users.
{% endupdate %}

{% update date="2026-03-30" tags="improvements,fixes" %}
## Some smaller improvements and fixes

We’re preparing for a big launch tomorrow, so in the meantime here’s a quick roundup of all the smaller improvements and fixes we’ve shipped in the last week.

### Improvements

* We’ve added the option to make table header row sticky in your published docs. So if you have long tables with lots of content in, the header row will stay at the top of the page as site visitors scroll, giving them extra context for each column.
* If you delete a page from a published space, we’ll now warn you in the modal that deleting the page may affect existing links back to the page. This warning will only appear when the deleted page will leave behind a published URL that could stop working.
* You can now set your docs site’s light/dark mode default to match your end-user’s system setting. Before you could only choose light more or dark mode as the default.
* You can now localize announcement messages and header links on your docs site, meaning you can tailor the top nav to match your site’s languages whenever an end-user choose a language variant.
* We’ve added an improved alert in the Git Sync setup flow that clearly explains why you can’t continue with the installation if you do not have the correct permissions.
* When you want to delete a page or a piece of reusable content you’ll now see the title of the page reusable content in the delete modal, making it easier to confirm that you’re deleting the right one.

### Fixes

* Fixed an error that could occur when you tried to turn text into a list item in the editor.
* Removed a hard cap on menu height that meant that sometimes longer menus would have options that were hidden below a scroll.
* Fixed the text in a page’s ‘Copy’ submenu to **Copy page** to make it clearer that it copies the current page to the clipboard.
* Fixed a node key error that could occur when deleting a code block.
{% endupdate %}

{% update date="2026-03-23" tags="new-releases" %}
## Copy and paste pages between spaces and change requests

{% embed url="https://youtu.be/nSZtojcjMVE?autoplay=1&_loop=1" %}

You now copy and paste entire pages between spaces and change requests, helping you duplicate content across different sites or site sections more easily.

To copy a page, open the page’s **Actions menu** <picture><source srcset="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FkixcrcbwaIFBTlO0PGzx%2Factions-dark.svg?alt=media&#x26;token=cf2d0f65-ce2b-4862-96ef-c0cb118bd456" media="(prefers-color-scheme: dark)"><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2Feau6xpR5czwHgUx2Fx2I%2Factions-light.svg?alt=media&#x26;token=264689bb-f225-48fc-b8e5-d64dd9d7966f" alt=""></picture> from either the table of content or the top of the page and choose **Copy > Copy page**.

When you then switch to another space or change request, you can click the **Add new +** or **Insert +** buttons in the table of contents and you’ll see the option to paste your copied page.

Alongside this improvement, we’ve also added the option to **Copy title as link** for your page — allowing you to paste a nicely styled link to the selected page, ideal for getting feedback.
{% endupdate %}

{% update date="2026-03-19" tags="new-releases,improvements,fixes" %}
## Site level permissions

Admins can now [set permissions at a site level](../documentation/publish/publish-a-docs-site/#site-permissions), allowing you to control who can view and edit your site content all in one place.

To edit your site’s permissions, head to your site’s Overview page and click the **Permissions** <picture><source srcset="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2Ffrh2NbzpXq5vPp9HknzY%2Fsite-permissions-dark.svg?alt=media&#x26;token=5773d477-f052-4fd8-bc03-57d1d7eb4630" media="(prefers-color-scheme: dark)"><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FwLS2uUQuwPGEWXaQF7DG%2Fsite-permissions.svg?alt=media&#x26;token=de8ca78b-7f01-4a7d-9936-31b5503ae60d" alt=""></picture> icon in the top-right corner. You can also open your site’s **Settings** tab and select **Manage permissions**.

#### Improvements

* Your end-users can now use pan and zoom controls in Mermaid blocks, making it easier for them to view and navigate through complex drawings and charts.
* We’ve improved search result ranking by prioritizing exact phrase matches over partial matches. That means if you know precisely what you’re looking for, you’re more likely to find it at the top of your search results when typing.

#### Fixes

* Fixed an issue that meant using computed content with Git Sync resulted in pages being duplicated rather than edited when the change request is updated.
* Fixed an issue with some site links that meant the URL was incorrect and resulting in a ‘Page not found’ error.
* Fixed a bug with email notifications that meant the ‘View change request’ button wasn’t clickable.
* Fixed an editor bug that meant adding an accent at the start of an empty line could break the editor’s functionality.
* Fixed a bug with the icon picker that meant tooltips would stay on-screen even as you scrolled through the grid.
* Fixed an issue that meant members with editor permissions on content couldn’t use GitBook Agent to edit content in change requests. Now they will be able to use the Agent as expected.
* Fixed an issue that meant the API could be slow or unreliable when fetching information from large organizations or complex docs sites.
* Fixed an issue that meant text with inline code formatting would wrap inconsistently inside table cells. Now they will wrap correctly without hyphens or truncation.
* Fixed an issue with AI-translated spaces that meant adaptive content wasn’t being displayed correctly.
{% endupdate %}

{% update date="2026-03-12" tags="new-releases,improvements,fixes" %}
## Add tags to your pages, update blocks and table of contents

{% embed url="https://youtu.be/-tJ64CkI_bA" %}

You can now add [tags](../documentation/create-content/content-structure/page/tags.md) to your docs to help add extra context to specific pages, updates or features in your docs.

You can add tags to any page, as well as to individual update blocks (like this one). And if you add one or more tags to a page, you can also optionally choose to display one of them in your docs site’s table of contents.

This is ideal for highlighting beta features, new releases, or adding extra information about the content of the page for readers or LLMs.

Adding tags will automatically create metadata for the page — and tags can be optionally hidden from view without removing this metadata.

Plus, you can customize tags across your docs with their own colors and icons, allowing you to highlight important tags with eye-catching design.

### Improvements

* We’ve updated the styles of OpenAPI blocks to show a better hierarchy within the Responses section, and clearer titles throughout.
* You can now access and search through variables within the inline insert palette. Hit <kbd>/</kbd> in any text block to open the palette to find variables faster.
* The pop-up notifications that appear in the bottom-right of the screen are now clickable. So if someone requests a review on a content update, you can simply click the notification to jump straight to it.
* GitBook Assistant can now ask your end-users multiple-choice questions right inside the chat, similar to Codex and Cursor.

### Fixes

* Fixed some small visual bugs within the Files management modal.
* Fixed a bug that caused certain pages to return a 500 error instead of loading correctly when accessed via a redirect on sites using conditions.
* Fixed a bug with the Agent’s input field that meant that long prompts overran the sidebar and couldn’t be scrolled. Now you’ll see a smaller, scrollable input.
{% endupdate %}

{% update date="2026-03-10" tags="new-releases" %}
## Update blocks with RSS and tag support for changelogs

With update blocks, you can create a regular changelog (like this one) using dedicated blocks that are formatted with updates in mind.

Update blocks support [tags](../documentation/create-content/content-structure/page/tags.md) for simple categorization. And when you create a changelog using update blocks it will automatically create an RSS feed so end-users can subscribe and get the latest product updates automatically.
{% endupdate %}

{% update date="2026-03-04" tags="new-releases,improvements,fixes" %}
## Add social accounts to your site header

<figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FymXt2N69tGC765iCPMr7%2Fsocial-accounts-header%402x.png?alt=media&#x26;token=b0286ddf-1304-4348-801b-1671d9498441" alt="A screenshot of a docs site published using GitBook with four social icons in the header bar"><figcaption></figcaption></figure>

A few weeks ago we added the option to add social accounts to your site footer. And today, we’re adding the option to move those social accounts up to your site’s header bar for more visibility.

The accounts will appear as a group of icons on the right side of the header, next to any header links you have on your site.

### Improvements

* You can now add a new block at the bottom of any page simply by clicking in the empty space after the last line. Doing so will insert a new empty block, ready for you to add content.
* We’ve added support for external URLs as a redirect destination when setting up redirects within the app. So if you’ve moved a resource to your marketing site or blog, you can redirect to that page using the built-in controls.

### Fixes

* Fixed a bug that prevented members with Commenter permissions from accessing change requests from the **Change Requests** section in the sidebar.
* Fixed a bug that meant hovering over an empty block would hide its placeholder text.
* Fixed a bug that was preventing people from dragging and dropping images from the **Library** sidebar onto a page.
* Fixed an issue that meant words in the translation glossary were still being translated. Now those terms will remain as written in the glossary.
* Fixed a bug with the change request overview screen that meant some entries were getting cut off when the window was narrow.
* Fixed an issue that meant you could type in an expandable block when it was outside the viewport. Now it will automatically scroll to the active block.
{% endupdate %}

{% update date="2026-02-23" tags="new-releases,improvements,fixes" %}
## Edit and manage reusable content more easily

<figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2Fouw4ii8j40aGmOxDS0ux%2Freusable-content-dialog%402x.png?alt=media&#x26;token=2e726cfc-83e8-4a20-9e2d-3bad3c288386" alt=""><figcaption></figcaption></figure>

We’ve added a new menu that opens when you select some reusable content from any space’s Library. The menu shows a read-only (but interactive) version of your reusable content — which means you can open expandable blocks and click through tabs, but can’t edit them within the menu.

You can also update the name of your content or delete it from the menu — useful for previewing and managing reusable content in spaces that contain a lot of them.

## Custom icons in hint blocks

You can now customize [the icon](../documentation/create-content/formatting/inline.md#icons) in any hint block using the thousands of icons available in the icon picker.

{% hint style="success" icon="gitbook" %}
There are more than 4,300 icons to choose from in the icon picker — including the GitBook icon <i class="fa-sparkles">:sparkles:</i>
{% endhint %}

To change the icon, click the block’s current icon within the hint block to open the icon picker. To change the hint block style (e.g. info, warning or success), open the block’s **Options menu** <picture><source srcset="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FTz4cibInUfu2cb005Na8%2Foptions-dark.svg?alt=media&#x26;token=0849b16e-a06a-46b5-8b68-ed3c14ffaf3f" media="(prefers-color-scheme: dark)"><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FGSVJN7uZvFaa8D204fO5%2Foptions-light.svg?alt=media&#x26;token=12cbb65e-c311-4395-808e-8ca11a0db126" alt=""></picture>

### Improvements

* You can now split and merge stepper blocks easily, making it easier to work with them in the editor. In any stepper block, navigate to the step’s body copy and hit <kbd>Enter</kbd> three times to create an empty block between the steps. You can also remove an empty block between steppers to merge them together.
* We’ve improved the interactions when dragging and dropping blocks in the editor. Drop targets are larger, and there’s a clearer visual indicator of where your content will land when you drop it.
* If you’re using conditional content, you can now toggle block conditions on and off more easily from the block’s **Options menu** <picture><source srcset="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FTz4cibInUfu2cb005Na8%2Foptions-dark.svg?alt=media&#x26;token=0849b16e-a06a-46b5-8b68-ed3c14ffaf3f" media="(prefers-color-scheme: dark)"><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FGSVJN7uZvFaa8D204fO5%2Foptions-light.svg?alt=media&#x26;token=12cbb65e-c311-4395-808e-8ca11a0db126" alt=""></picture>.
* The editor will now remember your code block preferences when you create another code block to save you time. So if you enable Line numbers, With caption, Wrap code, and/or Expandable from the code block’s **Actions menu** <picture><source srcset="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FkixcrcbwaIFBTlO0PGzx%2Factions-dark.svg?alt=media&#x26;token=cf2d0f65-ce2b-4862-96ef-c0cb118bd456" media="(prefers-color-scheme: dark)"><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2Feau6xpR5czwHgUx2Fx2I%2Factions-light.svg?alt=media&#x26;token=264689bb-f225-48fc-b8e5-d64dd9d7966f" alt=""></picture> those settings will be maintained when you create another code block.

### Fixes

* Fixed a bug that prevented text color formatting from applying correctly in the editor.
* Fixed an issue that meant variables within hyperlinked text weren’t resolving properly. Now the variable will resolve and the text will appear as intended, with the link included.
* Fixed a permissions issue that meant members without edit permissions could access (but not save) site customization options. Now they’ll see an ‘Access denied’ message instead.
* Fixed a bug that meant a branch’s history wouldn’t include the entire history if change request updates were included.
{% endupdate %}

{% update date="2026-02-11" tags="new-releases,improvements,fixes" %}
## Add a search or Ask AI bar to your page in two clicks

<figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2F94CRxbjE8PxJUUVdBqHK%2Finline-assistant-button%402x.png?alt=media&#x26;token=ed11b1d0-f1ab-403c-8624-0da0313ca160" alt="Search bar and Ask AI bar button variants on a documentation page"><figcaption></figcaption></figure>

At the end of last year we added a new way to add AI Assistant and search bars to your documentation pages — as button variants.

We heard from you that these new options were a little hard to find, so we’ve added them directly to the **Insert** menu.

<figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FG4LOb8x4lDivnNkfKHHF%2Finsert-palette-assistant%402x.png?alt=media&#x26;token=9d54d9c1-fc6f-45be-a902-1af78d15ef3a" alt="The Insert menu showing options to add a search bar or an Ask AI bar"><figcaption></figcaption></figure>

Now, if you want to add a search bar or a prompt bar for GitBook Assistant, they’re a couple of clicks away. And of course, you can then customize them to pre-fill questions, tweak the preview text or change the icon.

### Improvements

* We’ve added a new option to [expandable blocks](../documentation/create-content/blocks/expandable.md) — you can now have them expanded by default on your site. So if you want expandables to be collapsible, but open when visitors first view your page, you can. The new option is available in the **Block options** <picture><source srcset="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FTz4cibInUfu2cb005Na8%2Foptions-dark.svg?alt=media&#x26;token=0849b16e-a06a-46b5-8b68-ed3c14ffaf3f" media="(prefers-color-scheme: dark)"><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FGSVJN7uZvFaa8D204fO5%2Foptions-light.svg?alt=media&#x26;token=12cbb65e-c311-4395-808e-8ca11a0db126" alt=""></picture> menu.
* When you insert [OpenAPI specs](../documentation/create-content/openapi/) at the root of a space, any main tags in the spec that contain subtags — but no operations themselves — now get turned into page groups automatically. If you want to move them into a page group or subpage, they will still be inserted as normal (i.e. a page with subpages for subtags).
* Switching tabs in your site’s **Customization** menu will now automatically scroll to the top of the panel, making it easier to edit your settings.
* You can now override the default personality and tone of [GitBook Agent’s](https://app.gitbook.com/s/NkEGS7hzeqa35sMXQZ4X/gitbook-agent) output. So if you want more verbose outputs, or for it to follow a specific style or tone, you can simply tell the Agent and it will override the default tone.
* We’ve moved the **Social preview** option for your docs site into the recently-added **Sharing** tab in your site’s **Customization** menu. Before, you could add a social preview through your site’s settings menu — but it makes more sense to be in the Sharing tab with other social sharing options.

### Fixes

* Fix multiple occurrences of reusable content not working in the same page on published content or search
* Fixed an issue that meant the **Turn into** option in the block options menu wasn’t searchable.
* Fixed an issue with the link menu that made it difficult to find specific spaces, pages or subpages using search.
* Fixed a bug with change request titles that meant focus would shift to the page title when the editor loaded in a change request and stop you editing the change request title.
{% endupdate %}

{% update date="2026-01-29" tags="new-releases,improvements,fixes" %}
## Code themes for published docs

{% embed url="https://youtu.be/dcFLov32yAQ" %}

We’ve just added a ton of new [code themes](../documentation/manage-your-site/customization/icons-colors-and-themes.md#code-theme-premium-and-ultimate) for your published docs.

You can now choose from our standard themes — which use your site’s semantic colors — or one of 60 themes from [Shiki](https://shiki.style/themes).

You can choose your code theme for light and dark mode individually. And you can use any light or dark color scheme in any mode (e.g. a dark code theme when your docs are in light mode).

Want to set a separate theme for your [API blocks](../documentation/create-content/openapi/)? No problem — you can override them by clicking the **Customize per block type** <picture><source srcset="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FVcOvRJC3EAr05oYwadaw%2Fsettings%20-%20dark.svg?alt=media&#x26;token=b11ee2c4-9a73-4fa9-8ca0-24a989b9a554" media="(prefers-color-scheme: dark)"><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FsszxJbVwDObQIY2eFDeE%2Fsettings%20-%20light.svg?alt=media&#x26;token=afd2a3d2-2c4e-49ab-bee3-f9b8827ad737" alt="Customize per block type icon"></picture> button in the **Customization** screen.

### Improvements

* You’ll notice some big improvements to the in-app search tool. We’ve added more structure and information to search results, and made it easier to browse and open the results with the keyboard, making it easier to find the content you need.
* We’ve made it easier to find [GitBook Agent](https://app.gitbook.com/s/NkEGS7hzeqa35sMXQZ4X/gitbook-agent) when editing your docs in a change request — you can now click the **Agent** button in the header bar to open a chat with the Agent.
  * We’ve also added new buttons so you can share feedback about specific messages within a chat with the Agent.
* The default title of a change request (e.g. John’s Jan 1 changes) is now just a placeholder, encouraging people to add descriptive subjects. This is particularly important if you use [merge rules](../documentation/collaborate/merge-rules.md) to require a subject for a change request before it can be merged.

### Fixes

* Fixed some permission issues for importing content and viewing a change request with comments.
* Fixed an issue that was causing GitBook to hang when loading space or change request content.
* Fixed a bug that meant pixel values didn’t show when resizing table with the pointer. They’ll now show as expected.
* Fixed an unexpected scroll issue in the Agent side panel.
{% endupdate %}

{% update date="2026-01-23" tags="new-releases,fixes" %}
## Improved side sheets and sidebar navigation for your docs site on mobile

{% embed url="https://youtu.be/6WW97Y6Ej0E?autoplay=1&_loop=1" %}

We’ve rolled out a new, more consistent side-sheet experience on published documentation for information that doesn’t fit on the screen.

Now, when users browse your docs on mobile, they can open your table of contents or AI Assistant and see the new side sheet in action. It really shines in the TOC, which also includes your site’s logo and a language picker, if you have translated your docs with variants.

## Add social accounts to your docs site

<figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FUnfr06sjeQipOfltXTDq%2Fsocial-accounts%402x.png?alt=media&#x26;token=9f20054c-e72f-4245-a48b-81bd840b9d21" alt="The Sharing tab in Customization with fields for adding social accounts"><figcaption></figcaption></figure>

You can now add social accounts to your docs site’s metadata and footer.

You can choose from a wide range of social accounts, including Facebook, Reddit, Slack and Medium. All the accounts you add will appear in your site’s metadata and footer — although you can toggle them off to remove them from the footer, but keep them in the metadata.

Head into the **Customization** menu and open the new **Sharing** tab to find the new option and add your socials.

### Fixed

* Fixed an issue with large tables that meant the scroll position would sometimes be incorrect or broken when selecting a cell.
* Fixed a bug with images that meant, if an image block was selected and you tried to open the image menu on a _different_ image block, the focus would jump back to the selected block rather than the image you just clicked.
{% endupdate %}

{% update date="2026-01-21" tags="new-releases,improvements,fixes" %}
## Jump to any image, file, variable or reusable content in the new Library

<figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FajUayCtuD9yWMT8wpRzd%2Fshow-in-library%402x.png?alt=media&#x26;token=6777e3b3-9ba0-4d2f-939a-d630071479d7" alt="The Library panel showing an item you can jump to in Library"><figcaption></figcaption></figure>

To add to last week’s TOC improvements, you can now select any image or file and jump directly to it in Library — making it easy to find, rename and spot duplicates of specific items fast.

This is particularly useful for spaces with larger libraries containing dozens or hundreds of items.

In addition to this, you can now also rename pages in the Pages tab of the table of contents with a double-click, just like you can with content within the Library tab.

### Improvements

* We’ve improved the way headings work with pasted content — so you can now paste content into a heading block and it will maintain the heading formatting, rather than keeping the text’s original formatting.
* It’s now easier than ever to resize table block columns, as we’ve made the grab area wider and easier to see
* You’ve been able to click the + button between two pages to add a new page or page group to the table of contents for a while now. But now the menu includes more options, including links, OpenAPI references and more.
* You can now add longer titles to table headers — they’ll expand to include the full title rather than truncating the text.
* We’ve also made a bunch of small improvements to comments, including:
  * Made the skeleton shown as a comment is loading match the actual layout of the comment popover.
  * Improved the color legibility and contrast of comment highlights on blocks for light and dark mode.
  * Increased the gaps between comments and added a border for easier distinction.
  * Reduced the spacing around the comment input to reduce the wasted space in the menu.

### Fixes

* Fixed a timezone bug in the version history that meant the relative date shown in the sidebar would sometimes be different to the timestamps of entries within those sections.
* Fixed an issue where the **Update** button was shown for a change request with conflicts. Now it will show the **Open editor** button as expected.
* Fixed an issue that meant GitBook Agent would sometimes edit your content when asked to review changes. Now it’ll just leave comments and suggestions instead.
* Fixed an issue that meant icons would sometimes disappear in the image toolbar.
* Fixed some small issues with search and improved the search experience in the new table of contents.
* Fixed a bug that meant your expanded code block state would be lost — now GitBook should remember whether you expanded or collapsed a code block.
* Fixed an issue that meant a change request’s Overview screen would crash if a user was a reader in the space.
* Fixed an issue that meant adding a link to a button would sometimes be delayed by the link palette loading. Now you can paste a URL and hit enter to add the link immediately.
* Fixed a bug that meant auto-translated pages with images within table blocks would remove the images.
* Fixed a bug that meant importing ZIP files on Windows operating systems would fail. ZIP imports should now work as expected.
* Fixed a bug with icon colors that meant background colors were changed rather than the icon itself’s color.
{% endupdate %}

{% update date="2026-01-16" tags="new-releases" %}
## TOC improvements: a new and improved home for files, variables and reusable content

{% embed url="https://youtu.be/gg-VZP2wl-I?autoplay=1&_loop=1&cc_load_policy=1" %}

We’ve given the table of contents sidebar in the GitBook app an upgrade, making it easier to use and manage the files, variables and reusable content in your space.

The TOC is now split into two sections: **Pages** and **Library**. As you’d expect, the Pages section contains all the page content for your space — along with **a new search bar** that lets you quickly find the page you want, with the results updating as you type.

The **new Library section** brings together the Files and Reusable content tabs that were in the TOC before, as well as any variables you have in your spaces.

<figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FpAxYdRWvQX2mWuu7hlHB%2Ftoc-library%402x.png?alt=media&#x26;token=a47d0e90-14fd-4e16-bfec-9bdc87474ae2" alt="The updated table of contents with Pages and Library sections"><figcaption></figcaption></figure>

And this Library tab brings some big improvements to how you use and manage that content:

* You can click into any content type in the Library, then use search and sorting to find what you need.
* Images and files are split into separate groups, making it easier to find what you need fast.
* You can drag-and-drop items from the Library panel onto the page — including images and files
* The Library remembers where you left off, so you can jump straight back in.
* You can rename any library item inline — just double-click and type your new name.
* You can find and insert reusable content from other spaces using a drop-down at the top.
* Lists are no longer paginated and can handle over 1,000 items smoothly.

In short: the new TOC is a huge upgrade that will make handling the assets in your space easier than ever.
{% endupdate %}

{% update date="2026-01-12" tags="new-releases,improvements,fixes" %}
## Quickly improve any page with AI using preset prompts

<figure><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FyG14hTKvLRhq3vwUDpNO%2Fpage-actions.png?alt=media&#x26;token=a9aa1f93-442c-47c5-be72-b337d28f9b65" alt="The Improve menu showing preset prompts for editing a page with AI"><figcaption></figcaption></figure>

You can now tell GitBook Agent to complete common actions using [a new **Improve** menu](../documentation/gitbook-agent/write-and-edit-with-ai.md#improve-page-content-with-gitbook-agent) that offers quick presets to improve your page. You can access the new menu from the editor by hovering over the page title, or from the page’s **Actions menu** <picture><source srcset="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2FkixcrcbwaIFBTlO0PGzx%2Factions-dark.svg?alt=media&#x26;token=cf2d0f65-ce2b-4862-96ef-c0cb118bd456" media="(prefers-color-scheme: dark)"><img src="https://2672413337-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FPGZZo1PCN4rYgFLPD8Cl%2Fuploads%2Feau6xpR5czwHgUx2Fx2I%2Factions-light.svg?alt=media&#x26;token=264689bb-f225-48fc-b8e5-d64dd9d7966f" alt="Actions menu icon"></picture>.

From the Improve menu, you can tell the Agent to:

* Add an icon for the page
* Generate a page description based on its content
* Fix spelling and grammar
* Rewrite for consistency with other pages
* Optimize for SEO
* Add a summary and next steps section
* Link to related topics and pages
* Divide the single page into multiple pages

The first two options are conditional — so if your page already has an icon and description, you won’t see those choices in the menu.

Select any option and the Agent will instantly get to work on your task — helping you get your change request ready to merge.

{% hint style="info" %}
This feature uses [GitBook Agent](https://app.gitbook.com/s/NkEGS7hzeqa35sMXQZ4X/gitbook-agent), which is available to users on Pro and Enterprise plans. See [our pricing page](https://www.gitbook.com/pricing) for more details.
{% endhint %}

### Improvements

* We’ve improved typography across the app to make the most of the new font and improve legibility and hierarchy across menus and other interfaces.

### Fixes

* Fixed an issue that meant semantic colors wouldn’t show properly when adding an announcement banner to your site from the customization menu. Now the options will show your custom semantic colors as expected.
* Fixed a bug that meant the inline image toolbar wouldn’t appear in the correct place when you dropped an inline image into the editor.
* Fixed a bug with reusable content imported via Git Sync that meant the ‘Last edited’ time didn’t appear in the listing within the GitBook app.
* Fixed a bug with GitBook Agent that could result in the GitBook app crashing when rendering the chat conversation.
* Improved the alignment of text within menus when one menu item has an icon.
* Fixed a small bug that caused a strange effect when you hovered over the border between two connected expandable blocks.
{% endupdate %}

{% update date="2026-01-05" tags="improvements,fixes" %}
## New Year improvements and bug fixes :tada:

Happy new year! We’re kicking off the new year with some small but mighty improvements and fixes that the team shipped since the last update in December. Stay tuned for more releases soon!

### Improvements

* When you navigate through previous revisions of a space using the [version history](../documentation/create-content/version-control.md), you’ll now automatically land on the first page that contains changes, saving you time navigating to the pages you need.
* You can now add [file blocks](../documentation/create-content/blocks/insert-files.md) within [expandable blocks](../documentation/create-content/blocks/expandable.md), giving you more options to add content to your page.

### Fixes

* Fixed a bug that could occur if a page was deleted at the same time as being queued to be indexed.
* Fixed an issue that meant GitBook Agent would sometimes throw up an error when parsing a stream of valid Markdown.
* Fixed several visual bugs:
  * Diff icons used the wrong white values and colors, so were hard to see in dark mode — now they’re more legible and look great.
  * Restored the breadcrumb in the version history.
  * Diff icons weren’t showing tooltips when viewing a revision in space history.
  * Improved the contrast of green text and red text in diff view.
* Fixed a bug that meant returning to a space from an old space revision would continue showing diff highlighting.
* Fixed a crash that could result in a crash when joining a new organization.
{% endupdate %}
{% endupdates %}
