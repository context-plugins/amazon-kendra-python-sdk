<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataSources — operations

Accessor: `client.data_sources` · Source: `amazon_kendra/apis/data_sources.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_sources.create_data_source

- **Route**: `POST /#CreateDataSource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_data_source(x_amz_target: XAmzTargetAwsKendraFrontendServiceDataSourcesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDataSourceErrorBody]`
- **Error**: `CreateDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKendraFrontendServiceDataSourcesApiOrStr` | `amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_data_sources_api.py` |
| `CreateDataSourceErrorBody` | `amazon_kendra/errors/create_data_source_error.py` |

### client.data_sources.delete_data_source

- **Route**: `POST /#DeleteDataSource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_data_source(x_amz_target: XAmzTargetDeleteDataSourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDataSourceErrorBody]`
- **Error**: `DeleteDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDataSourceOrStr` | `amazon_kendra/models/enums/x_amz_target_delete_data_source.py` |
| `DeleteDataSourceErrorBody` | `amazon_kendra/errors/delete_data_source_error.py` |

### client.data_sources.describe_data_source

- **Route**: `POST /#DescribeDataSource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_data_source(x_amz_target: XAmzTargetDescribeDataSourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDataSourceErrorBody]`
- **Error**: `DescribeDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDataSourceOrStr` | `amazon_kendra/models/enums/x_amz_target_describe_data_source.py` |
| `DescribeDataSourceErrorBody` | `amazon_kendra/errors/describe_data_source_error.py` |

### client.data_sources.list_data_source_sync_jobs2

- **Route**: `POST /#ListDataSourceSyncJobs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_data_source_sync_jobs2(x_amz_target: XAmzTargetListDataSourceSyncJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDataSourceSyncJobs2ErrorBody]`
- **Error**: `ListDataSourceSyncJobs2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDataSourceSyncJobsOrStr` | `amazon_kendra/models/enums/x_amz_target_list_data_source_sync_jobs.py` |
| `ListDataSourceSyncJobs2ErrorBody` | `amazon_kendra/errors/list_data_source_sync_jobs2_error.py` |

### client.data_sources.list_data_sources

- **Route**: `POST /#ListDataSources`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_data_sources(x_amz_target: XAmzTargetListDataSourcesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDataSourcesErrorBody]`
- **Error**: `ListDataSourcesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDataSourcesOrStr` | `amazon_kendra/models/enums/x_amz_target_list_data_sources.py` |
| `ListDataSourcesErrorBody` | `amazon_kendra/errors/list_data_sources_error.py` |

### client.data_sources.start_data_source_sync_job2

- **Route**: `POST /#StartDataSourceSyncJob`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_data_source_sync_job2(x_amz_target: XAmzTargetStartDataSourceSyncJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartDataSourceSyncJob2ErrorBody]`
- **Error**: `StartDataSourceSyncJob2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartDataSourceSyncJobOrStr` | `amazon_kendra/models/enums/x_amz_target_start_data_source_sync_job.py` |
| `StartDataSourceSyncJob2ErrorBody` | `amazon_kendra/errors/start_data_source_sync_job2_error.py` |

### client.data_sources.update_data_source

- **Route**: `POST /#UpdateDataSource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_data_source(x_amz_target: XAmzTargetUpdateDataSourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDataSourceErrorBody]`
- **Error**: `UpdateDataSourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDataSourceOrStr` | `amazon_kendra/models/enums/x_amz_target_update_data_source.py` |
| `UpdateDataSourceErrorBody` | `amazon_kendra/errors/update_data_source_error.py` |

