---
description: >-
  Turn records from a database, registry, or internal service into one GitBook
  page each, and keep the pages up to date with a script
---

# Generating reference pages from structured data with the GitBook API

Some reference content starts out as data: error codes in a registry file, configuration options in a schema, integrations in a database. Writing a page for each record by hand is slow, and the pages drift out of date as soon as the data changes. Instead, you can generate the pages from the data with the GitBook API.

This guide walks through a Python script that publishes each record in a file as a GitBook page. On each run, the script compares the file with the pages and writes only what changed to a change request. Once it’s set up, you update the reference section by editing the file.

The example publishes 62 error codes for a fictional messaging API, stored in `errors.yaml`. Each record becomes a page under an **Error reference** page. You can see the result on the [example site](https://content-api-guides.gitbook.io/nebula-content-sync-example/errors/error-reference).

### When to use the GitBook API instead of Git Sync or GitBook Agent

Use the GitBook API when a script publishes structured records that live in another system. Other sources of content have a better fit:

* If your Markdown already lives in a repository, use [Git Sync](../../documentation/docs-as-code/git-sync/).
* If you want a model to write or revise prose, use [GitBook Agent](../../documentation/gitbook-agent/overview.md) or [MCP for your docs](../../documentation/docs-as-code/gitbook-mcp.md).
* If you’re documenting an API from an OpenAPI spec, use [GitBook’s OpenAPI support](../../documentation/create-content/openapi/).

### Build the sync script with a coding agent

A coding agent can write the sync script for your own registry, in the language you work in. Paste this prompt into Claude Code, Cursor, Codex, or another agent, and answer its questions about your file and space:

{% prompt description="Build a script that publishes a registry file as GitBook pages and keeps them in sync." openInAIProviders="true" %}
```markdown
Build a script that publishes my registry file as GitBook pages — one page per record — and keeps them in sync, using the GitBook REST API directly.

1. Read the GitBook API reference before writing code, and take field names and limits from it. Start with https://gitbook.com/docs/developers/gitbook-api/api-reference/change-requests/change-request-content/apply-a-batch-of-content-changes-to-a-change-request.md, then the pages for listing pages in a change request, and for creating, listing and merging change requests. Find them in https://gitbook.com/docs/llms.txt.
2. Ask me which language to write it in, then for the registry file, the field that identifies each record, the field that lists related records, the space ID and the path of the parent page. Read the API token from the `GITBOOK_API_TOKEN` environment variable, and never print it. If the parent page doesn't exist, offer to create it: insert it in its own first batch, then use its ID as `into` for the record pages.
3. Work in one change request. Look for an unmerged change request with the script's subject line among my `draft` and `open` change requests (the list returns one status per request) and use it. If there isn't one, plan against the live content and create a change request only when there are changes. Read and write the same change request.
4. List the pages under the parent page and work out which records are new, changed, unchanged or removed. Leave pages without a record ID alone.
5. Give each new page a `stableKey` of `<parent page slug>-<record ID>`, an explicit `slug`, and two page variables: `record_id`, and `sync_hash`, a hash of the record plus the titles of its related records that still exist. Match pages to records by `record_id` — the API can't look up a page by its stable key.
6. Write the difference with `insert_page`, `update_page` and `delete_page`, in batches of at most 50 changes. Send `expectedRevision` with every batch, using the revision from the previous response. Add `?compat=false` so the response lists created pages with their IDs and `ref`s.
7. Turn related records into links: `/pages/<id>` for a page that exists, and `./<ref>.md` for a page created in the same batch, where `ref` is the record ID set on that page's `insert_page`. Write links to pages from later batches as plain text, then update those pages after the last batch.
8. Add a `--dry-run` flag, and only merge (`POST …/change-requests/{id}/merge`) if I pass `--merge`.

Keep dependencies to a minimum: the language's standard library, plus a parser for my registry's format if it needs one. Run `--dry-run` first, show me the plan, and wait for my yes before writing anything.
```
{% endprompt %}

The agent shows you its plan before it writes anything, and it merges only if you ask it to. Review the change request it opens before you merge it.

The prompt uses generic names such as `record_id` because it has to work for any registry. The example script in the rest of this guide uses names that fit its data: the page variable is `error_code`, and stable keys look like `error-invalid_api_key`.

### Build the sync script yourself

The rest of this guide walks through the example script, which does the same work as the script the agent builds. You need the following before you begin:

* A GitBook space with a parent page for the generated pages, for example `errors/error-reference`.
* A [personal access token](../../developers/gitbook-api/authentication.md) with **Read & write** access, from an account that can edit the space. To merge from the script, the account also needs permission to merge.
* Python 3 and PyYAML (`pip install pyyaml`).
* The [`sync.py` script and `errors.yaml` example](https://github.com/GitbookIO/content-sync-example).

Set the token and the space ID in your shell:

```bash
export GITBOOK_API_TOKEN="your_api_token_here"
export GITBOOK_SPACE_ID="your_space_id"
```

### How the sync script matches pages to records

Each record in the registry has a code, a status, a title, a description, a resolution, a category, and a list of related codes:

```yaml
- code: invalid_api_key
  status: 401
  title: The API key is not valid
  category: authentication
  description: The key does not match any key in your account. It may have a typo or belong to another account.
  resolution: Copy the key again from the dashboard. Check that your secret store has no extra whitespace.
  related: [missing_api_key, revoked_api_key, expired_api_key]
```

The script gives each page two identifiers:

* **A stable key**, set when the page is created, such as `error-invalid_api_key`. GitBook derives the page ID from the stable key. If you delete a page and later create it again with the same key, it gets the same ID back, and existing links to it work again.
* **Page variables**, which hold the error code and a hash of the record. The API can’t look up a page by its stable key, but it returns each page’s variables when you list pages. A single request tells the script which page belongs to which record, and whether the record has changed.

### Write the sync script step by step

{% stepper %}
{% step %}
#### Find the pages the script manages

List the pages in the space, find the parent page, and index its subpages by the error code in their variables. A subpage without an error code wasn’t created by the script, so the script leaves it alone:

```python
    # Pages the script created carry the error code in a page variable.
    managed = {}
    for page in parent.get("pages", []):
        code = (page.get("variables") or {}).get("error_code")
        if code:
            managed[code] = page
        else:
            print(f"  note: leaving '{page['title']}' alone (not created by this script)")
```
{% endstep %}

{% step %}
#### Plan the changes

Compare each record’s hash with the hash stored on its page:

```python
    for code, record in sorted(records.items()):
        page = managed.get(code)
        if page is None:
            plan["insert"].append(code)
        elif (page.get("variables") or {}).get("sync_hash") != fingerprint(record, records):
            plan["update"].append(code)
        else:
            plan["unchanged"].append(code)
    plan["delete"] = sorted(code for code in managed if code not in records)
```

The hash covers the record and the titles of the related codes that still exist. When you remove a code, the hash of every page that links to it changes, so the script updates those pages and turns the link into plain text marked as removed.

{% hint style="info" %}
GitBook normalizes Markdown when it stores it. Links come back as page paths and table columns are re-padded, so a page you read back won’t match what you sent, even when nothing changed. Compare hashes instead of Markdown.
{% endhint %}
{% endstep %}

{% step %}
#### Render each page

The script renders each record as Markdown, with the category tag in the frontmatter and a list of related errors. A link to another error page takes one of two forms:

```python
        def link_for(code):
            if code in ids:
                return f"/pages/{ids[code]}"
            if code in batch_refs:
                return f"./{code}.md"
            return None
```

`/pages/<id>` points to a page that already exists. `./<ref>.md` points to a page created in the same request, using the `ref` set on that page’s `insert_page`. GitBook resolves both forms when it applies the changes, so links also work inside an unmerged change request.
{% endstep %}

{% step %}
#### Write the changes to a change request

The script sends the plan to `POST /spaces/{spaceId}/change-requests/{changeRequestId}/content` as `insert_page`, `update_page`, and `delete_page` operations. Every page gets the same fields:

```python
def page_fields(record, records, markdown):
    code = record["code"]
    return {
        "title": code,
        "slug": page_slug(code),  # always explicit: a title change must not move the page
        "variables": {"error_code": code, "sync_hash": fingerprint(record, records)},
        "document": {"markdown": markdown},
    }
```

{% hint style="warning" %}
Always send `slug`. If an update has a new title and no slug, GitBook derives a new slug from the title, and the page moves to a new URL.
{% endhint %}

The same request creates any missing tags first, with `insert_tags`. All the tags sit under one category, `error-category`, because a page can carry tags but not categories.

The request is plain HTTP, so any language can send it. Each of the following examples sends a batch that creates one page, and assumes you already have the change request ID, its current revision, and the parent page’s ID:

{% tabs %}
{% tab title="Python" %}
```python
import json
import os
import urllib.request

url = (f"https://api.gitbook.com/v1/spaces/{os.environ['GITBOOK_SPACE_ID']}"
       f"/change-requests/{change_request_id}/content?compat=false")
body = {
    "expectedRevision": revision,
    "changes": [{
        "operation": "insert_page",
        "ref": "invalid_api_key",
        "stableKey": "error-invalid_api_key",
        "into": parent_page_id,
        "title": "invalid_api_key",
        "slug": "invalid-api-key",
        "variables": {"error_code": "invalid_api_key", "sync_hash": "3f2a9c1e8b7d6a54"},
        "document": {"markdown": "# invalid_api_key\n\nThe API key is not valid.\n"},
    }],
}
request = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST", headers={
    "Authorization": f"Bearer {os.environ['GITBOOK_API_TOKEN']}",
    "Content-Type": "application/json",
})
with urllib.request.urlopen(request) as response:
    result = json.load(response)

revision = result["changeRequest"]["revision"]  # send with the next batch
created = {c["ref"]: c["page"]["id"] for c in result["changes"] if c["object"] == "created_page"}
```
{% endtab %}

{% tab title="TypeScript" %}
```typescript
const url =
  `https://api.gitbook.com/v1/spaces/${process.env.GITBOOK_SPACE_ID}` +
  `/change-requests/${changeRequestId}/content?compat=false`;
const body = {
  expectedRevision: revision,
  changes: [{
    operation: "insert_page",
    ref: "invalid_api_key",
    stableKey: "error-invalid_api_key",
    into: parentPageId,
    title: "invalid_api_key",
    slug: "invalid-api-key",
    variables: { error_code: "invalid_api_key", sync_hash: "3f2a9c1e8b7d6a54" },
    document: { markdown: "# invalid_api_key\n\nThe API key is not valid.\n" },
  }],
};
const response = await fetch(url, {
  method: "POST",
  headers: {
    Authorization: `Bearer ${process.env.GITBOOK_API_TOKEN}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify(body),
});
if (!response.ok) throw new Error(`${response.status} ${await response.text()}`);
const result = await response.json();

revision = result.changeRequest.revision; // send with the next batch
const created = Object.fromEntries(
  result.changes
    .filter((c: any) => c.object === "created_page")
    .map((c: any) => [c.ref, c.page.id]),
);
```
{% endtab %}

{% tab title="cURL" %}
```bash
curl -X POST "https://api.gitbook.com/v1/spaces/$GITBOOK_SPACE_ID/change-requests/$CHANGE_REQUEST_ID/content?compat=false" \
  -H "Authorization: Bearer $GITBOOK_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d @- <<JSON
{
  "expectedRevision": "$REVISION",
  "changes": [{
    "operation": "insert_page",
    "ref": "invalid_api_key",
    "stableKey": "error-invalid_api_key",
    "into": "$PARENT_PAGE_ID",
    "title": "invalid_api_key",
    "slug": "invalid-api-key",
    "variables": {"error_code": "invalid_api_key", "sync_hash": "3f2a9c1e8b7d6a54"},
    "document": {"markdown": "# invalid_api_key\n\nThe API key is not valid.\n"}
  }]
}
JSON
```
{% endtab %}
{% endtabs %}

The response includes the change request’s new revision, which you send with the next batch. With `?compat=false`, it also lists the ID of each created page next to the `ref` you gave it.
{% endstep %}

{% step %}
#### Run the sync script

Preview the plan:

```bash
python sync.py --dry-run
```

Write the changes:

```bash
python sync.py
```

The script prints a summary and a link to the change request. Review the change request in GitBook and merge it there, or merge from the script:

```bash
python sync.py --merge
```

If you run the script again without changing the registry, it finds nothing to do and writes nothing.

By default, the script keeps writing to the change request it opened earlier, as long as that change request isn’t merged. Two flags change this:

* `--new` opens a new change request, even if an earlier one is still open.
* `--change-request <ID or number>` writes to a specific change request, for example to finish a run that failed partway.
{% endstep %}
{% endstepper %}

### How the sync script behaves on repeated runs

The script is designed to run repeatedly, whether you start it by hand or from CI:

* **It reuses one change request.** The script looks for an unmerged change request it opened earlier and keeps writing to it, instead of opening a new one on every run.
* **A write fails if the change request has changed.** Every write sends `expectedRevision`, the revision the script read. If anyone changed the change request since then, GitBook rejects the write with a `409` error and applies none of it.
* **Each batch is all or nothing, but a run isn’t.** If the second of two batches fails, the first batch stays in the change request. The next run reads the change request again and writes only what’s missing.

To find the change request it opened earlier, the script lists the token owner’s draft and open change requests and matches them by subject line. The list endpoint returns one status at a time, so the script asks for each status in turn:

```python
    for status in ("draft", "open"):  # the list only returns one status at a time
        result = api("GET", f"/spaces/{space}/change-requests?status={status}&creator={me}&limit=100")
        found += [cr for cr in result["items"] if cr["subject"] == SUBJECT]
```

### Limitations of the sync script

* A request takes at most 50 changes. The script splits larger syncs into batches, and links pages across batches in a second pass.
* The script compares the registry with the stored hash, not with the page. If someone edits a generated page in GitBook, the edit stays until the record changes. Say on the parent page that its subpages are generated, so editors know to change the registry instead.
* If you change the page template in `render`, bump `TEMPLATE_VERSION` in `sync.py`. Otherwise the hashes don’t change, and the script doesn’t re-render existing pages.
* Deleting a page and creating it again with the same stable key takes two separate requests. Across two runs this works, and the page keeps its ID.

### Next steps after your first sync

The pages under **Error reference** now come from `errors.yaml`. Each run brings them in line with the file and leaves the changes in one change request for you to review.

To run the script every time `errors.yaml` changes, see [Running a GitBook API sync from continuous integration (CI)](run-a-gitbook-api-sync-from-ci.md). It covers storing the token, reviewing the change requests the script opens, and fixing failed runs.

The script also works for other reference data with a stable identifier, such as CLI commands or configuration options. To adapt it, change the registry file, the `render` function, and the parent page path.

[→ GitBook API authentication](../../developers/gitbook-api/authentication.md)

[→ GitBook API reference](../../developers/gitbook-api/api-reference/)

[→ Keep your docs in sync with Git Sync](../../documentation/docs-as-code/git-sync/)
