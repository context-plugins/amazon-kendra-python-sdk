<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataSourceSyncJobApi — operations

Accessor: `client.data_source_sync_job_api` · Source: `amazon_kendra/apis/data_source_sync_job_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_source_sync_job_api.list_data_source_sync_jobs

- **Route**: `POST /#ListDataSourceSyncJobs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_data_source_sync_jobs(x_amz_target: XAmzTargetAwsKendraFrontendServiceDataSourceSyncJobApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDataSourceSyncJobsErrorBody]`
- **Error**: `ListDataSourceSyncJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKendraFrontendServiceDataSourceSyncJobApiOrStr` | `amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_data_source_sync_job_api.py` |
| `ListDataSourceSyncJobsErrorBody` | `amazon_kendra/errors/list_data_source_sync_jobs_error.py` |

### client.data_source_sync_job_api.start_data_source_sync_job

- **Route**: `POST /#StartDataSourceSyncJob`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_data_source_sync_job(x_amz_target: XAmzTargetStartDataSourceSyncJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartDataSourceSyncJobErrorBody]`
- **Error**: `StartDataSourceSyncJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartDataSourceSyncJobOrStr` | `amazon_kendra/models/enums/x_amz_target_start_data_source_sync_job.py` |
| `StartDataSourceSyncJobErrorBody` | `amazon_kendra/errors/start_data_source_sync_job_error.py` |

### client.data_source_sync_job_api.stop_data_source_sync_job

- **Route**: `POST /#StopDataSourceSyncJob`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_data_source_sync_job(x_amz_target: XAmzTargetStopDataSourceSyncJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopDataSourceSyncJobErrorBody]`
- **Error**: `StopDataSourceSyncJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopDataSourceSyncJobOrStr` | `amazon_kendra/models/enums/x_amz_target_stop_data_source_sync_job.py` |
| `StopDataSourceSyncJobErrorBody` | `amazon_kendra/errors/stop_data_source_sync_job_error.py` |

