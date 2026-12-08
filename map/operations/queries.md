<!-- Generated file — do not edit; regenerated with the SDK. -->

# Queries — operations

Accessor: `client.queries` · Source: `amazon_kendra/apis/queries.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.queries.query2

- **Route**: `POST /#Query`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def query2(x_amz_target: XAmzTargetQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, Query2ErrorBody]`
- **Error**: `Query2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetQueryOrStr` | `amazon_kendra/models/enums/x_amz_target_query.py` |
| `Query2ErrorBody` | `amazon_kendra/errors/query2_error.py` |

### client.queries.retrieve2

- **Route**: `POST /#Retrieve`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def retrieve2(x_amz_target: XAmzTargetRetrieveOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, Retrieve2ErrorBody]`
- **Error**: `Retrieve2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRetrieveOrStr` | `amazon_kendra/models/enums/x_amz_target_retrieve.py` |
| `Retrieve2ErrorBody` | `amazon_kendra/errors/retrieve2_error.py` |

