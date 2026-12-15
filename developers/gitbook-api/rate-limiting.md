---
description: Learn about the rate limits the GitBook API enforces
---

# Rate limiting

The GitBook API limits how many requests each API token can make in a given window.

## Default limit

Most API operations share one default limit: **5,000 requests per hour per token**. Read and write requests count the same. GitBook counts requests in a sliding window, so capacity returns gradually as older requests age out of the hour.

GitBook doesn't publish a table of limits for every endpoint, and the OpenAPI specification doesn't list rate limits. A few operations have their own limits, which are described where they apply. For example, [inviting members through the GitBook MCP server](https://gitbook.com/docs/docs-as-code/gitbook-mcp) is limited to 2 invites per minute. Limits can differ by token type and can change as GitBook protects the API, so don't hard-code a number in your client. Read the headers below instead. Every response includes the limit that applied to that request.

## Rate limit headers

The response's HTTP headers are the authoritative source for the current number of API calls available to you or your app at any given time. The returned HTTP headers of any API request show your current rate limit status, as described below.

| Header Name             | Description                                                                                                            |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| `X-RateLimit-Limit`     | The maximum number of requests you're permitted to make in the current rate limit window.                              |
| `X-RateLimit-Remaining` | The number of requests remaining in the current rate limit window.                                                     |
| `X-RateLimit-Reset`     | The time at which the current rate limit window resets in [UTC epoch seconds](http://en.wikipedia.org/wiki/Unix_time). |

If you exceed the rate limit, an API error response is returned:

```shell
> HTTP/2 429
> X-RateLimit-Limit: 5000
> X-RateLimit-Remaining: 0
> X-RateLimit-Reset: 1377013266

> {
>    "error": {
>        "code": 429,
>        "message": "API rate limit exceeded. Please try again in 60 seconds"
>    }
> }
```

Wait until the time in `X-RateLimit-Reset` before you retry. To stay under the limit, spread requests out over time and check `X-RateLimit-Remaining` before sending a batch.
