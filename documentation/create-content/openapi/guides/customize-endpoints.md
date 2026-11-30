---
description: >-
  Use OpenAPI extensions to add custom code samples, describe enums, mark
  operations as unstable or deprecated, hide operations, and document webhooks
---

# Customize your endpoints

GitBook renders your OpenAPI spec as it's written, and reads `x-` extensions in the spec to change how individual endpoints appear. Use them to show your own code samples, explain enum values, flag unstable or deprecated operations, and keep internal operations out of the reference.

For the full list of supported extensions, see the [Extensions reference](../extensions-reference.md).

### Add custom code samples

GitBook can automatically generate generic code examples for each API operation. If you'd prefer to showcase custom or more detailed snippets, add `x-codeSamples` to your OpenAPI definition. This way, you control how your endpoints are demonstrated and can offer language- or SDK-specific examples.

{% code title="openapi.yaml" %}
```yaml
paths:
  /users:
    get:
      summary: Retrieve users
      x-codeSamples:
        - lang: JavaScript
          label: Node SDK
          source: |
            import { createAPIClient } from 'my-api-sdk';

            const client = createAPIClient({ apiKey: 'my-api-key' });
            client.users.list().then(users => {
              console.log(users);
            });
        - lang: Java
          label: Java SDK
          source: |
            MyApiClient client = new MyApiClient("my-api-key");
            List<User> users = client.getUsers();
            System.out.println(users);
```
{% endcode %}

`x-codeSamples` is an array of code sample objects. Each object defines:

* `lang`: the language of the code, for example JavaScript or Java.
* `label`: a short label for the code block.
* `source`: the code snippet.

#### Use SDK examples from a generator

<details>

<summary>How do I add custom code samples from Fern?</summary>

Use Fern-generated SDK examples as custom code samples in your OpenAPI definition.

This guide covers finding the generated examples, formatting `x-codeSamples`, and adding them to an API operation.

<button type="button" class="button secondary" data-action="ask" data-query="How do I add custom code samples from Fern to my GitBook API documentation? Show me how to find Fern-generated SDK examples, format x-codeSamples, and add them to an OpenAPI operation. Include links to the relevant docs pages." data-icon="gitbook-assistant">Open guide</button>

</details>

<details>

<summary>How do I add custom code samples from Stainless?</summary>

Use Stainless-generated SDK examples as custom code samples in your OpenAPI definition.

This guide covers finding the generated examples, formatting `x-codeSamples`, and adding them to an API operation.

<button type="button" class="button secondary" data-action="ask" data-query="How do I add custom code samples from Stainless to my GitBook API documentation? Show me how to find Stainless-generated SDK examples, format x-codeSamples, and add them to an OpenAPI operation. Include links to the relevant docs pages." data-icon="gitbook-assistant">Open guide</button>

</details>

<details>

<summary>How do I add custom code samples from HeyAPI?</summary>

Use HeyAPI-generated SDK examples as custom code samples in your OpenAPI definition.

This guide covers finding the generated examples, formatting `x-codeSamples`, and adding them to an API operation.

<button type="button" class="button secondary" data-action="ask" data-query="How do I add custom code samples from HeyAPI to my GitBook API documentation? Show me how to find HeyAPI-generated SDK examples, format x-codeSamples, and add them to an OpenAPI operation. Include links to the relevant docs pages." data-icon="gitbook-assistant">Open guide</button>

</details>

### Describe enum values

When an API operation includes an enum, you can add `x-enumDescriptions` to provide more context about each option. GitBook displays the enum values and their descriptions in a table next to the operation.

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0'
info: ...
components:
  schemas:
    project_status:
      type: string
      enum:
        - LIVE
        - PENDING
        - REJECTED
      x-enumDescriptions:
        LIVE: The project is live.
        PENDING: The project is pending approval.
        REJECTED: The project was rejected.
```
{% endcode %}

### Mark an operation as experimental, alpha, or beta

Use `x-stability` to communicate that an endpoint is unstable or in progress. It helps users avoid endpoints that aren't ready for production. Supported values: `experimental`, `alpha`, `beta`.

<pre class="language-yaml" data-title="openapi.yaml"><code class="lang-yaml">paths:
  /pet:
    put:
      operationId: updatePet
<strong>      x-stability: experimental
</strong></code></pre>

### Deprecate an operation

To mark an operation as deprecated, add the `deprecated: true` attribute.

<pre class="language-yaml" data-title="openapi.yaml"><code class="lang-yaml">paths:
  /pet:
    put:
      operationId: updatePet
<strong>      deprecated: true
</strong></code></pre>

Optionally specify when support ends by including `x-deprecated-sunset`:

<pre class="language-yaml" data-title="openapi.yaml"><code class="lang-yaml">paths:
  /pet:
    put:
      operationId: updatePet
<strong>      deprecated: true
</strong><strong>      x-deprecated-sunset: 2030-12-05
</strong></code></pre>

### Hide an operation from the API reference

To hide an operation from your API reference, add the `x-internal: true` or `x-gitbook-ignore: true` attribute.

<pre class="language-yaml" data-title="openapi.yaml"><code class="lang-yaml">paths:
  /pet:
    put:
      operationId: updatePet
<strong>      x-internal: true
</strong></code></pre>

To hide every operation grouped under a tag, declare the tag with `x-internal: true` or `x-gitbook-ignore: true`:

<pre class="language-yaml" data-title="openapi.yaml"><code class="lang-yaml">tags:
  - name: admin
<strong>    x-internal: true
</strong></code></pre>

Leaving a tag out of the `tags` array doesn't hide its operations.

### Hide a response sample

Add the `x-hideSample: true` attribute to a response object to exclude it from the response samples section.

<pre class="language-yaml" data-title="openapi.yaml"><code class="lang-yaml">paths:
  /pet:
    put:
      operationId: updatePet
<strong>      responses:
</strong><strong>        200:
</strong><strong>          x-hideSample: true
</strong></code></pre>

### Document a webhook endpoint

GitBook supports OpenAPI 3.1, including webhook endpoints.

The `webhooks` field is part of OpenAPI 3.1, so your specification must declare an OpenAPI 3.1 version. You can define webhooks directly in your OpenAPI file, and GitBook renders them alongside your other API operations. For version support across OpenAPI docs, see [OpenAPI compatibility](../#openapi-compatibility).

{% code title="openapi.yaml" %}
```yaml
---
openapi: 3.1.0 # Webhooks are available starting from OpenAPI 3.1

webhooks:
  newPet:
    post:
      summary: New pet event
      description: Information about a new pet in the system
      requestBody:
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/Pet"
      responses:
        "200":
          description: Return a 200 status to indicate that the data was received successfully
```
{% endcode %}
