---
description: >-
  Learn how to add and update an OpenAPI specification in the GitBook app or
  from the CLI
keywords:
  - swagger
---

# Add an OpenAPI specification

If you have an OpenAPI spec, you can add it to your organization by uploading the file directly, linking to a hosted URL, or using the [GitBook CLI](https://gitbook.com/docs/developers/integrations/reference).

GitBook accepts [Swagger 2.0](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/2.0.md), [OpenAPI 3.0](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.3.md), and [OpenAPI 3.1](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.1.1.md) specifications for file uploads, hosted URLs, and CLI publishing. For the current compatibility summary, see [OpenAPI compatibility](./#openapi-compatibility).

<figure><img src="../../.gitbook/assets/25_12_10_generate_api_docs@2x.png" alt="A GitBook screenshot showing the modal for generating API docs automatically"><figcaption></figcaption></figure>

### How to add a specification

1. Open the **OpenAPI** section in the sidebar
2. Click on **Add specification**
3. Give your specification a name. This helps identify it, especially if you manage multiple specs
4. Choose one of the following:
   * Upload a file (e.g. _openapi.yaml_)
   * Enter a URL to a hosted spec
   * Use the CLI to publish the spec

<figure><img src="../../.gitbook/assets/25_12_10_api_spec_modal@2x.png" alt="A GitBook screenshot showing the Add an OpenAPI specification modal"><figcaption><p>Add an OpenAPI specification modal.</p></figcaption></figure>

### Add a specification with GitBook Agent

You can also ask [GitBook Agent](../../gitbook-agent/overview.md) to add a specification from a link, an attached file, or a specification already in your organization. GitBook Agent adds the specification and inserts a full API reference that stays in sync with it.

If the specification is publicly available, the API reference includes a link to download it. A private specification stays private.

### Update your specification

You can update your OpenAPI specification at any time using the GitBook UI or the CLI, regardless of how it was initially added.

#### In GitBook Application

In the OpenAPI panel:

* If your spec is linked to a URL:
  * GitBook checks for updates automatically **every 6 hours**.
  * To fetch updates immediately, click **Check for updates**.
* If your spec was uploaded as a file:
  * Click **Update** to upload a new version.
* You can switch from a File to a URL source by clicking on **Edit** in the breadcrumb actions menu.

#### Using the CLI

Use the same command to update your specification:

```bash
gitbook openapi publish --spec api-spec-name --organization organization_id <path-or-url>
```

You can also use the CLI to **Check for updates** by running the publish command on the same URL.

Read our [support-for-ci-cd-with-api-blocks.md](guides/support-for-ci-cd-with-api-blocks.md "mention") guide to learn how to automate the update of your specification.
