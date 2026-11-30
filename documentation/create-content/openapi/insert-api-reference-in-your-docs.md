---
description: >-
  Insert complete API reference from your OpenAPI spec or pick individual
  operations or schemas
---

# Insert API reference in your docs

GitBook allows you to automatically generate pages related to the endpoints you have in your OpenAPI spec. These pages will contain OpenAPI operation blocks, allowing you and your visitors to test your endpoints and explore them further based on the information found in the spec.

{% hint style="success" %}
Endpoints added from your spec will continue to be updated anytime your spec is updated. See the [Update your specification](add-an-openapi-specification.md#update-your-specification) section for more info.
{% endhint %}

### Automatically create OpenAPI pages from your spec

After you’ve [added your OpenAPI spec](add-an-openapi-specification.md), you can generate endpoint pages by inserting an **OpenAPI Reference** in the table of contents of a section.

<figure><img src="../../.gitbook/assets/25_12_10_create_api_pages@2x.png" alt="A GitBook screenshot showing how to insert API references into the table of contents of a section"><figcaption><p>Insert API References in the table of contents of a section.</p></figcaption></figure>

{% stepper %}
{% step %}
**Generate pages from OpenAPI**

In the section where you’d like to generate endpoint pages, click the **Add new...** button from the bottom of your section’s [table of contents](../../reference/gitbook-ui.md#table-of-contents).

From here, click **OpenAPI Reference**.
{% endstep %}

{% step %}
**Choose your OpenAPI spec**

Choose your previously uploaded OpenAPI spec. Then choose a **Page structure**. To compare the two options, see [Choose a page structure](#choose-a-page-structure).

* **One page per tag**
* **One page per operation**

You can also choose to add a models page and a download link. Click **Insert** to generate the reference.
{% endstep %}

{% step %}
**Manage your API operations**

GitBook will automatically generate pages based on your OpenAPI spec and the tags set inside its definition. If you choose **One page per operation**, GitBook groups the generated operation pages by tag.

Head to [Structure your API reference](guides/structuring-your-api-reference.md) to organize pages with tags.
{% endstep %}
{% endstepper %}

### Choose a page structure

Choose the structure that matches how people browse your API. In both, GitBook uses your OpenAPI tags to organize the reference.

Both structures start from the same OpenAPI data:

{% code title="openapi.yaml" %}
```yaml
paths:
  /users:
    get:
      tags:
        - users
      summary: List users
    post:
      tags:
        - users
      summary: Create user
```
{% endcode %}

#### One page per tag

**One page per tag** creates one page for each tag, and each page lists all operations with that tag. With this structure, both operations appear on the same generated page for the `users` tag.

Use it when each tag represents a clear section of your API. It works well when you want overview pages, fewer entries in the navigation, and related endpoints on the same page.

#### One page per operation

**One page per operation** creates one page for each operation, and GitBook groups those pages by tag in the table of contents. With this structure, GitBook creates one page for `GET /users` and one page for `POST /users`, both under the `users` tag group.

Use it when you want direct links to individual endpoints. It works well for large APIs, or when each endpoint needs its own page in the navigation.

To control order, hierarchy, page titles, icons, and descriptions, see [Structure your API reference](guides/structuring-your-api-reference.md).

### Add an individual OpenAPI block

Alternatively, you can add OpenAPI operations or schemas from your spec individually to pages throughout your docs.

{% stepper %}
{% step %}
**Add a new OpenAPI block**

Open the block selector by pressing **/**, and search for OpenAPI.
{% endstep %}

{% step %}
**Choose your OpenAPI spec**

Choose your previously uploaded OpenAPI spec, and click **Continue** to choose the endpoints you’d like to use.
{% endstep %}

{% step %}
**Choose the operations or schemas you’d like to insert**

Pick the operations and the schemas you want to insert in your docs and click **Insert**.
{% endstep %}
{% endstepper %}
