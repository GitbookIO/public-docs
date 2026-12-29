---
description: The complete reference of OpenAPI extensions supported by GitBook
---

# Extensions reference

You can enhance your OpenAPI specification using extensions — custom fields that start with the `x-` prefix. These extensions let you add extra information and tailor your API documentation to suit different needs.

GitBook allows you to adjust how your API looks and works on your published site through a range of different extensions you can add to your OpenAPI spec.

Head to our [guides section](guides/) to learn more about using OpenAPI extensions to configure your documentation.

<details>

<summary><code>x-page-title | x-displayName</code></summary>

Change the display name of a tag used in the navigation and page title.

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0'
info: ...
tags:
  - name: users
    x-page-title: Users
```
{% endcode %}

</details>

<details>

<summary><code>x-page-description</code></summary>

Add a description to the page.

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0'
info: ...
tags:
  - name: "users"
    x-page-title: "Users"
    x-page-description: "Manage user accounts and profiles."
```
{% endcode %}

</details>

<details>

<summary><code>x-page-icon</code></summary>

Add a Font Awesome icon to the page. See available icons [here](https://fontawesome.com/search).

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0'
info: ...
tags:
  - name: "users"
    x-page-title: "Users"
    x-page-description: "Manage user accounts and profiles."
    x-page-icon: "user"
```
{% endcode %}

</details>

<details>

<summary><code>parent | x-parent</code></summary>

Add hierarchy to tags to organize your pages in GitBook.

{% hint style="warning" %}
`parent` is the official property name in OpenAPI 3.2+. If using OpenAPI versions before 3.2 (3.0.x, 3.1.x), use `x-parent` instead.
{% endhint %}

{% code title="openapi.yaml" %}
```yaml
openapi: '3.2'
info: ...
tags:
  - name: organization
  - name: admin
    parent: organization
  - name: user
    parent: organization    
```
{% endcode %}

</details>

<details>

<summary><code>x-hideTryItPanel</code></summary>

Show or hide the “Test it” button for an OpenAPI block.

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0'
info: ...
tags: [...]
paths:
  /example:
    get:
      summary: Example summary
      description: Example description
      operationId: examplePath
      responses: [...]
      parameters: [...]
      x-hideTryItPanel: true
```
{% endcode %}

</details>

<details>

<summary><code>x-expandAllResponses</code></summary>

Expand all response sections by default, instead of showing only one at a time.

Add it at the root to apply it to every operation. Add it on an operation to apply it to that one endpoint.

<pre class="language-yaml" data-title="openapi.yaml"><code class="lang-yaml">openapi: '3.0'
info: ...

# Expand all responses for every operation
<strong>x-expandAllResponses: true
</strong>
paths:
  /pets:
    get:
      summary: List pets
      responses: [...]
      # Opt out for a single operation
<strong>      x-expandAllResponses: false
</strong></code></pre>

</details>

<details>

<summary><code>x-expandAllModelSections</code></summary>

Expand all model/schema sections by default, showing nested object properties without requiring user interaction.

Add it at the root to apply it to every operation. Add it on an operation to apply it to that one endpoint.

<pre class="language-yaml" data-title="openapi.yaml"><code class="lang-yaml">openapi: '3.0'
info: ...

# Expand all model sections for every operation
<strong>x-expandAllModelSections: true
</strong>
paths:
  /pets:
    post:
      summary: Create a pet
      requestBody: [...]
      responses: [...]
      # Opt out for a single operation
<strong>      x-expandAllModelSections: false
</strong></code></pre>

</details>

<details>

<summary><code>x-enable-proxy</code></summary>

Route “Test it” requests through GitBook’s OpenAPI proxy.

Add it at the root to apply it to every operation. Add it on an operation to apply it to that one endpoint. Operations override the root value.

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0.3'
info: ...

# Enable proxy for all operations
x-enable-proxy: true

paths:
  /health:
    get:
      summary: Health check
      # Opt out for a single operation
      x-enable-proxy: false
      responses:
        '200':
          description: OK
```
{% endcode %}

Read more in [Using OpenAPI proxy](guides/using-openapi-proxy.md).

</details>

<details>

<summary><code>x-codeSamples</code></summary>

Show, hide, or include custom code samples for an OpenAPI block.

**Fields**

<table><thead><tr><th width="103.625">Field Name</th><th width="88.07421875" align="center">Type</th><th>Description</th></tr></thead><tbody><tr><td><code>lang</code></td><td align="center">string</td><td>Code sample language. Value should be one of the following <a href="https://github.com/github/linguist/blob/master/lib/linguist/popular.yml">list</a></td></tr><tr><td><code>label</code></td><td align="center">string</td><td>Code sample label, for example <code>Node</code> or <code>Python2.7</code>, <em>optional</em>, <code>lang</code> is used by default</td></tr><tr><td><code>source</code></td><td align="center">string</td><td>Code sample source code</td></tr></tbody></table>

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0'
info: ...
tags: [...]
paths:
  /example:
    get:
      summary: Example summary
      description: Example description
      operationId: examplePath
      responses: [...]
      parameters: [...]
      x-codeSamples:
        - lang: 'cURL'
          label: 'CLI'
          source: |
            curl -L \
            -H 'Authorization: Bearer <token>' \
            'https://api.gitbook.com/v1/user'
```
{% endcode %}

</details>

<details>

<summary><code>x-enumDescriptions</code></summary>

Add an individual description for each of the `enum` values in your schema.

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

</details>

<details>

<summary><code>x-internal | x-gitbook-ignore</code></summary>

Hide an endpoint from your API reference.

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0'
info: ...
tags: [...]
paths:
  /example:
    get:
      summary: Example summary
      description: Example description
      operationId: examplePath
      responses: [...]
      parameters: [...]
      x-internal: true
```
{% endcode %}

Add it to a tag in the `tags` array to hide every operation grouped under that tag.

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0'
info: ...
tags:
  - name: admin
    x-gitbook-ignore: true
```
{% endcode %}

</details>

<details>

<summary><code>x-stability</code></summary>

Mark endpoints that are unstable or in progress.

Supported values: `experimental`, `alpha`, `beta`.

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0'
info: ...
tags: [...]
paths:
  /example:
    get:
      summary: Example summary
      description: Example description
      operationId: examplePath
      x-stability: experimental
```
{% endcode %}

</details>

<details>

<summary><code>deprecated</code></summary>

Mark whether an endpoint is deprecated or not. Deprecated endpoints will give deprecation warnings in your published site.

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0'
info: ...
tags: [...]
paths:
  /example:
    get:
      summary: Example summary
      description: Example description
      operationId: examplePath
      responses: [...]
      parameters: [...]
      deprecated: true
```
{% endcode %}

</details>

<details>

<summary><code>x-deprecated-sunset</code></summary>

Add a sunset date to a deprecated operation.

Supported values: **ISO 8601** format (YYYY-MM-DD)

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0'
info: ...
tags: [...]
paths:
  /example:
    get:
      summary: Example summary
      description: Example description
      operationId: examplePath
      responses: [...]
      parameters: [...]
      deprecated: true
      x-deprecated-sunset: 2030-12-05
```
{% endcode %}

</details>

<details>

<summary><code>x-hideSample</code></summary>

Add `x-hideSample: true` to a response to hide it from the response samples:

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0'
info: ...
paths:
  /example:
    get:
      summary: Example summary
      operationId: examplePath
      responses:
        '200':
          description: OK
          x-hideSample: true
```
{% endcode %}

</details>

<details>

<summary><code>x-gitbook-mcp | x-gitbook-mcp-url</code></summary>

Show an **Available in MCP** badge on an operation that your Model Context Protocol (MCP) server exposes as a tool. If you add the URL of your server with `x-gitbook-mcp-url`, readers can copy it from the badge:

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0'
info: ...
x-gitbook-mcp-url: https://mcp.example.com/mcp
paths:
  /example:
    get:
      summary: Example summary
      operationId: examplePath
      x-gitbook-mcp: true
```
{% endcode %}

You can set `x-gitbook-mcp-url` at the root, on a path, or on an operation. GitBook uses the most specific value.

</details>

<details>

<summary><code>x-gitbook-prefix</code></summary>

Set the prefix that code samples add before the token of a security scheme, such as `Token` instead of `Bearer`:

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0'
info: ...
components:
  securitySchemes:
    apiKey:
      type: apiKey
      in: header
      name: Authorization
      x-gitbook-prefix: Token
```
{% endcode %}

`http` security schemes don’t support `x-gitbook-prefix`.

</details>

<details>

<summary><code>x-gitbook-token-placeholder</code></summary>

Set the token that code samples and the testing window show by default:

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0'
info: ...
components:
  securitySchemes:
    apiKey:
      type: apiKey
      in: header
      name: Authorization
      x-gitbook-token-placeholder: YOUR_API_TOKEN
```
{% endcode %}

</details>

<details>

<summary><code>x-gitbook-prefill</code></summary>

Fill in a visitor’s own credentials or server in the testing window and in code samples. Your site must use [adaptive content](../../publish/adaptive-content/). Add `x-gitbook-prefill` to a security scheme, a server, or a server variable:

{% code title="openapi.yaml" %}
```yaml
openapi: '3.0'
info: ...
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
      x-gitbook-prefill: '{{ visitor.claims.apiToken }}'
```
{% endcode %}

Read more in [Configuring the “Test it” button](guides/configuring-the-test-it-button.md#prefill-credentials-for-signed-in-visitors).

</details>
