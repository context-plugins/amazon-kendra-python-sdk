<!-- Generated file — do not edit; regenerated with the SDK. -->

# RescoreExecutionPlan — operations

Accessor: `client.rescore_execution_plan` · Source: `amazon_kendra/apis/rescore_execution_plan.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.rescore_execution_plan.create_rescore_execution_plan

- **Route**: `POST /#CreateRescoreExecutionPlan`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_rescore_execution_plan(x_amz_target: XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateRescoreExecutionPlanErrorBody]`
- **Error**: `CreateRescoreExecutionPlanErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApiOrStr` | `amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_rescore_execution_plan_api.py` |
| `CreateRescoreExecutionPlanErrorBody` | `amazon_kendra/errors/create_rescore_execution_plan_error.py` |

### client.rescore_execution_plan.delete_rescore_execution_plan

- **Route**: `POST /#DeleteRescoreExecutionPlan`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_rescore_execution_plan(x_amz_target: XAmzTargetDeleteRescoreExecutionPlanOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRescoreExecutionPlanErrorBody]`
- **Error**: `DeleteRescoreExecutionPlanErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteRescoreExecutionPlanOrStr` | `amazon_kendra/models/enums/x_amz_target_delete_rescore_execution_plan.py` |
| `DeleteRescoreExecutionPlanErrorBody` | `amazon_kendra/errors/delete_rescore_execution_plan_error.py` |

### client.rescore_execution_plan.describe_rescore_execution_plan

- **Route**: `POST /#DescribeRescoreExecutionPlan`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_rescore_execution_plan(x_amz_target: XAmzTargetDescribeRescoreExecutionPlanOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRescoreExecutionPlanErrorBody]`
- **Error**: `DescribeRescoreExecutionPlanErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRescoreExecutionPlanOrStr` | `amazon_kendra/models/enums/x_amz_target_describe_rescore_execution_plan.py` |
| `DescribeRescoreExecutionPlanErrorBody` | `amazon_kendra/errors/describe_rescore_execution_plan_error.py` |

### client.rescore_execution_plan.list_rescore_execution_plans

- **Route**: `POST /#ListRescoreExecutionPlans`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_rescore_execution_plans(x_amz_target: XAmzTargetListRescoreExecutionPlansOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRescoreExecutionPlansErrorBody]`
- **Error**: `ListRescoreExecutionPlansErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRescoreExecutionPlansOrStr` | `amazon_kendra/models/enums/x_amz_target_list_rescore_execution_plans.py` |
| `ListRescoreExecutionPlansErrorBody` | `amazon_kendra/errors/list_rescore_execution_plans_error.py` |

### client.rescore_execution_plan.update_rescore_execution_plan

- **Route**: `POST /#UpdateRescoreExecutionPlan`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_rescore_execution_plan(x_amz_target: XAmzTargetUpdateRescoreExecutionPlanOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateRescoreExecutionPlanErrorBody]`
- **Error**: `UpdateRescoreExecutionPlanErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateRescoreExecutionPlanOrStr` | `amazon_kendra/models/enums/x_amz_target_update_rescore_execution_plan.py` |
| `UpdateRescoreExecutionPlanErrorBody` | `amazon_kendra/errors/update_rescore_execution_plan_error.py` |

