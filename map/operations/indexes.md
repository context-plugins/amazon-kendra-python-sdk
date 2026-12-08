<!-- Generated file — do not edit; regenerated with the SDK. -->

# Indexes — operations

Accessor: `client.indexes` · Source: `amazon_kendra/apis/indexes.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.indexes.create_index

- **Route**: `POST /#CreateIndex`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_index(x_amz_target: XAmzTargetAwsKendraFrontendServiceIndexesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateIndexErrorBody]`
- **Error**: `CreateIndexErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKendraFrontendServiceIndexesApiOrStr` | `amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_indexes_api.py` |
| `CreateIndexErrorBody` | `amazon_kendra/errors/create_index_error.py` |

### client.indexes.delete_index

- **Route**: `POST /#DeleteIndex`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_index(x_amz_target: XAmzTargetDeleteIndexOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteIndexErrorBody]`
- **Error**: `DeleteIndexErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteIndexOrStr` | `amazon_kendra/models/enums/x_amz_target_delete_index.py` |
| `DeleteIndexErrorBody` | `amazon_kendra/errors/delete_index_error.py` |

### client.indexes.describe_index

- **Route**: `POST /#DescribeIndex`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_index(x_amz_target: XAmzTargetDescribeIndexOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeIndexErrorBody]`
- **Error**: `DescribeIndexErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeIndexOrStr` | `amazon_kendra/models/enums/x_amz_target_describe_index.py` |
| `DescribeIndexErrorBody` | `amazon_kendra/errors/describe_index_error.py` |

### client.indexes.update_index

- **Route**: `POST /#UpdateIndex`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_index(x_amz_target: XAmzTargetUpdateIndexOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateIndexErrorBody]`
- **Error**: `UpdateIndexErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateIndexOrStr` | `amazon_kendra/models/enums/x_amz_target_update_index.py` |
| `UpdateIndexErrorBody` | `amazon_kendra/errors/update_index_error.py` |

