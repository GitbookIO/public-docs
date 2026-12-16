# Cross-surface

| | |
| --- | --- |
| Tier | Deterministic. Can gate a pull request. |
| Status | Planned. Nothing runs yet. |
| Future job id | `cross-surface` |

## What it checks

The OpenAPI spec, the reference docs and the code samples agree. If the spec renames an operation or a parameter, the pages and samples that use it change too.

## Inputs

- The OpenAPI spec, currently `documentation/.gitbook/assets/openapi.yaml`.
- Pages under `developers/` that name operations, methods or parameters.
- Code samples in those pages, such as calls on the `@gitbook/api` client.

## Pass and fail

- Fail: a page or code sample uses an operation, client method or parameter that isn't in the spec.
- Fail: the pull request changes the spec and a page still uses the old name.
- Later: run the code samples against a test environment to check endpoint behavior. Not part of the first version.

## Open questions

- How to map OpenAPI operation ids to client method names. For example, the spec has both `askQueryInSpace` and `streamAskInSite`, but only some operations are exposed as client methods.
- Whether the spec in this repository is the source of truth, or a copy of one elsewhere.
