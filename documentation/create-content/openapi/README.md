---
description: >-
  Add an OpenAPI spec, insert your API reference, and let visitors test
  endpoints on the page with interactive blocks.
---

# Document an API

To document an API in GitBook, add your OpenAPI specification, insert the reference into your site, and customize how it looks and behaves. GitBook turns the spec into interactive, testable API blocks and keeps them in sync when the spec changes.

### How to document your API

1. [Add an OpenAPI specification](add-an-openapi-specification.md) by uploading a file, linking to a hosted URL, or publishing with the CLI.
2. [Insert API reference in your docs](insert-api-reference-in-your-docs.md) to generate pages for your endpoints, or add individual operations to any page.
3. [Structure your API reference](guides/structuring-your-api-reference.md) with tags, and choose between [one page per tag or one page per operation](guides/openapi-layouts.md).
4. [Customize your endpoints](guides/customize-endpoints.md) with custom code samples, enum descriptions, and stability or deprecation labels.
5. [Configure the “Test it” button](guides/configuring-the-test-it-button.md) so readers can try your API from the page.
6. [Automate updates with CI/CD](guides/support-for-ci-cd-with-api-blocks.md) to keep the reference current when your spec changes.

For every supported extension, see the [Extensions reference](extensions-reference.md).

### About OpenAPI specs

The OpenAPI Specification (OAS) is a framework that developers use to document REST APIs. Written in JSON or YAML, it outlines all your endpoints, parameters, schemas, and authentication schemes.

Once imported into GitBook, these documents are transformed into interactive and testable API blocks that visually represent your API methods—whether the specification is provided as a file or loaded from a URL.

### OpenAPI compatibility

GitBook supports importing and rendering these specification versions:

* [Swagger 2.0](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/2.0.md) — supported.
* [OpenAPI 3.0](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.3.md) — supported.
* [OpenAPI 3.1](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.1.1.md) — supported, including OpenAPI 3.1-only features such as `webhooks`.

{% openapi src="https://petstore3.swagger.io/api/v3/openapi.json" path="/pet" method="post" %}
[https://petstore3.swagger.io/api/v3/openapi.json](https://petstore3.swagger.io/api/v3/openapi.json)
{% endopenapi %}

### Test it (powered by Scalar)

GitBook’s OpenAPI block also supports a "test it" functionality, which allows your visitors to test your API methods with data and parameters filled in from the editor.

Because it's powered by [Scalar](https://scalar.com/), you won't need to leave the docs to see your API methods in action. See an example of this above.

#### FAQ

<details>

<summary>Why isn’t my spec loading?</summary>

{% hint style="info" %}
**Note:** This information only applies to **specs added by URL**.
{% endhint %}

If you added your specification via URL, your API must [allow cross-origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Origin) GET requests from your docs site. In your API’s CORS settings, allow the exact origin where your docs are hosted (e.g., `https://your-site.gitbook.io` or `https://docs.example.com`).\
\
If your endpoint is public and doesn’t use credentials, you can also return: `Access-Control-Allow-Origin: *`\
<br>

</details>
