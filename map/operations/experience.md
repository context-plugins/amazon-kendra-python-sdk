<!-- Generated file — do not edit; regenerated with the SDK. -->

# Experience — operations

Accessor: `client.experience` · Source: `amazon_kendra/apis/experience.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.experience.create_experience

- **Route**: `POST /#CreateExperience`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_experience(x_amz_target: XAmzTargetAwsKendraFrontendServiceExperienceApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateExperienceErrorBody]`
- **Error**: `CreateExperienceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKendraFrontendServiceExperienceApiOrStr` | `amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_experience_api.py` |
| `CreateExperienceErrorBody` | `amazon_kendra/errors/create_experience_error.py` |

### client.experience.delete_experience

- **Route**: `POST /#DeleteExperience`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_experience(x_amz_target: XAmzTargetDeleteExperienceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteExperienceErrorBody]`
- **Error**: `DeleteExperienceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteExperienceOrStr` | `amazon_kendra/models/enums/x_amz_target_delete_experience.py` |
| `DeleteExperienceErrorBody` | `amazon_kendra/errors/delete_experience_error.py` |

### client.experience.describe_experience

- **Route**: `POST /#DescribeExperience`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_experience(x_amz_target: XAmzTargetDescribeExperienceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeExperienceErrorBody]`
- **Error**: `DescribeExperienceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeExperienceOrStr` | `amazon_kendra/models/enums/x_amz_target_describe_experience.py` |
| `DescribeExperienceErrorBody` | `amazon_kendra/errors/describe_experience_error.py` |

### client.experience.list_experiences

- **Route**: `POST /#ListExperiences`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_experiences(x_amz_target: XAmzTargetListExperiencesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListExperiencesErrorBody]`
- **Error**: `ListExperiencesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListExperiencesOrStr` | `amazon_kendra/models/enums/x_amz_target_list_experiences.py` |
| `ListExperiencesErrorBody` | `amazon_kendra/errors/list_experiences_error.py` |

### client.experience.update_experience

- **Route**: `POST /#UpdateExperience`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_experience(x_amz_target: XAmzTargetUpdateExperienceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateExperienceErrorBody]`
- **Error**: `UpdateExperienceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateExperienceOrStr` | `amazon_kendra/models/enums/x_amz_target_update_experience.py` |
| `UpdateExperienceErrorBody` | `amazon_kendra/errors/update_experience_error.py` |

