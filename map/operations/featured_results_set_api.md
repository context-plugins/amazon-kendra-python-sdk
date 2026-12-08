<!-- Generated file — do not edit; regenerated with the SDK. -->

# FeaturedResultsSetApi — operations

Accessor: `client.featured_results_set_api` · Source: `amazon_kendra/apis/featured_results_set_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.featured_results_set_api.batch_delete_featured_results_set

- **Route**: `POST /#BatchDeleteFeaturedResultsSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_delete_featured_results_set(x_amz_target: XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDeleteFeaturedResultsSetErrorBody]`
- **Error**: `BatchDeleteFeaturedResultsSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApiOrStr` | `amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_featured_results_set_api.py` |
| `BatchDeleteFeaturedResultsSetErrorBody` | `amazon_kendra/errors/batch_delete_featured_results_set_error.py` |

### client.featured_results_set_api.create_featured_results_set

- **Route**: `POST /#CreateFeaturedResultsSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_featured_results_set(x_amz_target: XAmzTargetCreateFeaturedResultsSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateFeaturedResultsSetErrorBody]`
- **Error**: `CreateFeaturedResultsSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateFeaturedResultsSetOrStr` | `amazon_kendra/models/enums/x_amz_target_create_featured_results_set.py` |
| `CreateFeaturedResultsSetErrorBody` | `amazon_kendra/errors/create_featured_results_set_error.py` |

### client.featured_results_set_api.describe_featured_results_set

- **Route**: `POST /#DescribeFeaturedResultsSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_featured_results_set(x_amz_target: XAmzTargetDescribeFeaturedResultsSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFeaturedResultsSetErrorBody]`
- **Error**: `DescribeFeaturedResultsSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFeaturedResultsSetOrStr` | `amazon_kendra/models/enums/x_amz_target_describe_featured_results_set.py` |
| `DescribeFeaturedResultsSetErrorBody` | `amazon_kendra/errors/describe_featured_results_set_error.py` |

### client.featured_results_set_api.list_featured_results_sets

- **Route**: `POST /#ListFeaturedResultsSets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_featured_results_sets(x_amz_target: XAmzTargetListFeaturedResultsSetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFeaturedResultsSetsErrorBody]`
- **Error**: `ListFeaturedResultsSetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFeaturedResultsSetsOrStr` | `amazon_kendra/models/enums/x_amz_target_list_featured_results_sets.py` |
| `ListFeaturedResultsSetsErrorBody` | `amazon_kendra/errors/list_featured_results_sets_error.py` |

### client.featured_results_set_api.update_featured_results_set

- **Route**: `POST /#UpdateFeaturedResultsSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_featured_results_set(x_amz_target: XAmzTargetUpdateFeaturedResultsSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateFeaturedResultsSetErrorBody]`
- **Error**: `UpdateFeaturedResultsSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateFeaturedResultsSetOrStr` | `amazon_kendra/models/enums/x_amz_target_update_featured_results_set.py` |
| `UpdateFeaturedResultsSetErrorBody` | `amazon_kendra/errors/update_featured_results_set_error.py` |

