<!-- Generated file — do not edit; regenerated with the SDK. -->

# Thesaurus — operations

Accessor: `client.thesaurus` · Source: `amazon_kendra/apis/thesaurus.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.thesaurus.create_thesaurus

- **Route**: `POST /#CreateThesaurus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_thesaurus(x_amz_target: XAmzTargetAwsKendraFrontendServiceThesaurusApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateThesaurusErrorBody]`
- **Error**: `CreateThesaurusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKendraFrontendServiceThesaurusApiOrStr` | `amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_thesaurus_api.py` |
| `CreateThesaurusErrorBody` | `amazon_kendra/errors/create_thesaurus_error.py` |

### client.thesaurus.delete_thesaurus

- **Route**: `POST /#DeleteThesaurus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_thesaurus(x_amz_target: XAmzTargetDeleteThesaurusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteThesaurusErrorBody]`
- **Error**: `DeleteThesaurusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteThesaurusOrStr` | `amazon_kendra/models/enums/x_amz_target_delete_thesaurus.py` |
| `DeleteThesaurusErrorBody` | `amazon_kendra/errors/delete_thesaurus_error.py` |

### client.thesaurus.describe_thesaurus

- **Route**: `POST /#DescribeThesaurus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_thesaurus(x_amz_target: XAmzTargetDescribeThesaurusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeThesaurusErrorBody]`
- **Error**: `DescribeThesaurusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeThesaurusOrStr` | `amazon_kendra/models/enums/x_amz_target_describe_thesaurus.py` |
| `DescribeThesaurusErrorBody` | `amazon_kendra/errors/describe_thesaurus_error.py` |

### client.thesaurus.list_thesauri2

- **Route**: `POST /#ListThesauri`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_thesauri2(x_amz_target: XAmzTargetListThesauriOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListThesauri2ErrorBody]`
- **Error**: `ListThesauri2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListThesauriOrStr` | `amazon_kendra/models/enums/x_amz_target_list_thesauri.py` |
| `ListThesauri2ErrorBody` | `amazon_kendra/errors/list_thesauri2_error.py` |

### client.thesaurus.update_thesaurus

- **Route**: `POST /#UpdateThesaurus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_thesaurus(x_amz_target: XAmzTargetUpdateThesaurusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateThesaurusErrorBody]`
- **Error**: `UpdateThesaurusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateThesaurusOrStr` | `amazon_kendra/models/enums/x_amz_target_update_thesaurus.py` |
| `UpdateThesaurusErrorBody` | `amazon_kendra/errors/update_thesaurus_error.py` |

