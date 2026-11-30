---
description: >-
  Hide the Test it button, set up authentication and servers for the request
  runner, and proxy requests when your API blocks browser calls
---

# Configure the “Test it” button

The **Test it** button and its request window let readers try your API from the docs. Several OpenAPI extensions control what the runner shows and where it sends requests.

### Hide the Test it button

To hide the **Test it** button, add `x-hideTryItPanel` to an endpoint, or at the root of your OpenAPI spec.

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

### Enable authentication in the testing window

The request runner can only present and apply authentication if your spec declares it. Define schemes under `components.securitySchemes`, then attach them either globally with `security`, which applies to all operations, or per operation, which overrides the global setting.

#### Declare your auth scheme

Below are common patterns. Use straight quotes in YAML.

{% tabs %}
{% tab title="HTTP Bearer (e.g., JWT)" %}
```yaml
openapi: '3.0.3'
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT
```
{% endtab %}

{% tab title="API Key in header" %}
```yaml
openapi: '3.0.3'
components:
  securitySchemes:
    apiKeyAuth:
      type: apiKey
      in: header
      name: X-API-Key
```
{% endtab %}

{% tab title="OAuth2 (authorizationCode)" %}
```yaml
openapi: '3.0.3'
components:
  securitySchemes:
    oauth2:
      type: oauth2
      flows:
        authorizationCode:
          authorizationUrl: 'https://auth.example.com/oauth/authorize'
          tokenUrl: 'https://auth.example.com/oauth/token'
          scopes:
            read:items: 'Read items'
            write:items: 'Write items'
```
{% endtab %}
{% endtabs %}

#### Apply schemes globally or per operation

{% tabs %}
{% tab title="Global" %}
```yaml
openapi: '3.0.3'
security:
  - bearerAuth: []
paths: ...
```
{% endtab %}

{% tab title="Per-operation" %}
```yaml
paths:
  /reports:
    get:
      summary: Get reports
      security:
        - apiKeyAuth: []
      responses:
        '200':
          description: OK
```
{% endtab %}
{% endtabs %}

#### Customize the authorization prefix and token placeholder

You can customize the authorization prefix, for example `Bearer`, `Token`, or a custom string, and the token placeholder shown for a security scheme.

In your OpenAPI spec, under `components.securitySchemes`, define your scheme like this:

<pre class="language-yaml" data-title="openapi.yaml"><code class="lang-yaml">components:
  securitySchemes:
    apiKey:
      type: apiKey
      in: header
      name: Authorization
<strong>      x-gitbook-prefix: Token
</strong><strong>      x-gitbook-token-placeholder: YOUR_CUSTOM_TOKEN
</strong></code></pre>

These extensions:

* `x-gitbook-prefix` defines the prefix added before the token.
  * example: `Authorization: <x-gitbook-prefix> YOUR_API_TOKEN`
* `x-gitbook-token-placeholder` sets the default token value.
  * example: `Authorization: Bearer <x-gitbook-token-placeholder>`

{% hint style="warning" %}
`x-gitbook-prefix` is not supported for `http` security schemes because these schemes must follow standard IANA authentication definitions. [Learn more](https://www.iana.org/assignments/http-authschemes/http-authschemes.xhtml)
{% endhint %}

### Control the endpoint URL with servers

The request runner targets the URLs you define in the `servers` array. Declare one or more servers. You can also parameterize them with variables.

{% tabs %}
{% tab title="Single server" %}
```yaml
openapi: '3.0.3'
servers:
  - url: https://instance.api.region.example.cloud
```
{% endtab %}

{% tab title="Multiple servers" %}
```yaml
servers:
  - url: https://api.example.com
    description: Production
  - url: https://staging-api.example.com
    description: Staging
```
{% endtab %}

{% tab title="Server variables" %}
```yaml
servers:
  - url: https://{instance}.api.{region}.example.cloud
    variables:
      instance:
        default: acme
        description: Your tenant or instance slug
      region:
        default: eu
        enum:
          - eu
          - us
          - ap
        description: Regional deployment
```
{% endtab %}

{% tab title="Per-operation servers" %}
<pre class="language-yaml"><code class="lang-yaml"><strong>paths:
</strong>  /reports:
    get:
      summary: Get reports
      servers:
        - url: https://reports.api.example.com
      responses:
        '200':
          description: OK
</code></pre>
{% endtab %}
{% endtabs %}

### Fix CORS errors with the proxy

Browsers block cross-origin requests unless the API server opts in with CORS headers. Without CORS configured, **Test it** requests fail in the browser. GitBook can proxy these requests so they work even when your API server doesn't support CORS. The proxy routes them server-side through GitBook, which bypasses the restriction.

#### Enable the proxy for your whole spec

Add `x-enable-proxy: true` at the root of your OpenAPI spec.

<pre class="language-yaml"><code class="lang-yaml">openapi: '3.0.3'
<strong>x-enable-proxy: true
</strong>info:
  title: Example API
  version: '1.0.0'
servers:
  - url: https://api.example.com
</code></pre>

#### Enable or disable the proxy for an operation

Add `x-enable-proxy` on an operation.

<pre class="language-yaml"><code class="lang-yaml">openapi: '3.0.3'
info:
  title: Example API
  version: '1.0.0'
servers:
  - url: https://api.example.com
paths:
  /reports:
    get:
      summary: List reports
<strong>      x-enable-proxy: true
</strong>      responses:
        '200':
          description: OK
    post:
      summary: Create report
<strong>      x-enable-proxy: false
</strong>      responses:
        '201':
          description: Created
</code></pre>

{% hint style="info" %}
Operation-level `x-enable-proxy` takes precedence over the root-level value.
{% endhint %}

#### What the proxy supports

GitBook forwards all `HTTP` methods (`GET`, `POST`, `PUT`, `DELETE`, `PATCH`), headers, cookies, and request bodies.

#### Security

The proxy only forwards requests to the URLs listed in your spec's `servers` array. It can't be used to reach arbitrary URLs.

{% hint style="info" %}
Make sure your `servers` array includes every base URL you want to test against. If a URL isn't listed, **Test it** requests to that host will bypass the proxy.
{% endhint %}
