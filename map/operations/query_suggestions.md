<!-- Generated file — do not edit; regenerated with the SDK. -->

# QuerySuggestions — operations

Accessor: `client.query_suggestions` · Source: `amazon_kendra/apis/query_suggestions.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.query_suggestions.get_query_suggestions

- **Route**: `POST /#GetQuerySuggestions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_query_suggestions(x_amz_target: XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetQuerySuggestionsErrorBody]`
- **Error**: `GetQuerySuggestionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApiOrStr` | `amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_query_suggestions_api.py` |
| `GetQuerySuggestionsErrorBody` | `amazon_kendra/errors/get_query_suggestions_error.py` |

