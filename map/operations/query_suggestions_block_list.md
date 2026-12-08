<!-- Generated file — do not edit; regenerated with the SDK. -->

# QuerySuggestionsBlockList — operations

Accessor: `client.query_suggestions_block_list` · Source: `amazon_kendra/apis/query_suggestions_block_list.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.query_suggestions_block_list.create_query_suggestions_block_list

- **Route**: `POST /#CreateQuerySuggestionsBlockList`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_query_suggestions_block_list(x_amz_target: XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateQuerySuggestionsBlockListErrorBody]`
- **Error**: `CreateQuerySuggestionsBlockListErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApiOrStr` | `amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_query_suggestions_block_list_api.py` |
| `CreateQuerySuggestionsBlockListErrorBody` | `amazon_kendra/errors/create_query_suggestions_block_list_error.py` |

### client.query_suggestions_block_list.delete_query_suggestions_block_list

- **Route**: `POST /#DeleteQuerySuggestionsBlockList`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_query_suggestions_block_list(x_amz_target: XAmzTargetDeleteQuerySuggestionsBlockListOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteQuerySuggestionsBlockListErrorBody]`
- **Error**: `DeleteQuerySuggestionsBlockListErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteQuerySuggestionsBlockListOrStr` | `amazon_kendra/models/enums/x_amz_target_delete_query_suggestions_block_list.py` |
| `DeleteQuerySuggestionsBlockListErrorBody` | `amazon_kendra/errors/delete_query_suggestions_block_list_error.py` |

### client.query_suggestions_block_list.describe_query_suggestions_block_list

- **Route**: `POST /#DescribeQuerySuggestionsBlockList`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_query_suggestions_block_list(x_amz_target: XAmzTargetDescribeQuerySuggestionsBlockListOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeQuerySuggestionsBlockListErrorBody]`
- **Error**: `DescribeQuerySuggestionsBlockListErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeQuerySuggestionsBlockListOrStr` | `amazon_kendra/models/enums/x_amz_target_describe_query_suggestions_block_list.py` |
| `DescribeQuerySuggestionsBlockListErrorBody` | `amazon_kendra/errors/describe_query_suggestions_block_list_error.py` |

### client.query_suggestions_block_list.list_query_suggestions_block_lists

- **Route**: `POST /#ListQuerySuggestionsBlockLists`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_query_suggestions_block_lists(x_amz_target: XAmzTargetListQuerySuggestionsBlockListsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListQuerySuggestionsBlockListsErrorBody]`
- **Error**: `ListQuerySuggestionsBlockListsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListQuerySuggestionsBlockListsOrStr` | `amazon_kendra/models/enums/x_amz_target_list_query_suggestions_block_lists.py` |
| `ListQuerySuggestionsBlockListsErrorBody` | `amazon_kendra/errors/list_query_suggestions_block_lists_error.py` |

### client.query_suggestions_block_list.update_query_suggestions_block_list

- **Route**: `POST /#UpdateQuerySuggestionsBlockList`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_query_suggestions_block_list(x_amz_target: XAmzTargetUpdateQuerySuggestionsBlockListOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateQuerySuggestionsBlockListErrorBody]`
- **Error**: `UpdateQuerySuggestionsBlockListErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateQuerySuggestionsBlockListOrStr` | `amazon_kendra/models/enums/x_amz_target_update_query_suggestions_block_list.py` |
| `UpdateQuerySuggestionsBlockListErrorBody` | `amazon_kendra/errors/update_query_suggestions_block_list_error.py` |

