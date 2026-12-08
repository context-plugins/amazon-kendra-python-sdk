<!-- Generated file — do not edit; regenerated with the SDK. -->

# Faqs — operations

Accessor: `client.faqs` · Source: `amazon_kendra/apis/faqs.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.faqs.create_faq

- **Route**: `POST /#CreateFaq`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_faq(x_amz_target: XAmzTargetAwsKendraFrontendServiceFaqsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateFaqErrorBody]`
- **Error**: `CreateFaqErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKendraFrontendServiceFaqsApiOrStr` | `amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_faqs_api.py` |
| `CreateFaqErrorBody` | `amazon_kendra/errors/create_faq_error.py` |

### client.faqs.delete_faq

- **Route**: `POST /#DeleteFaq`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_faq(x_amz_target: XAmzTargetDeleteFaqOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteFaqErrorBody]`
- **Error**: `DeleteFaqErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteFaqOrStr` | `amazon_kendra/models/enums/x_amz_target_delete_faq.py` |
| `DeleteFaqErrorBody` | `amazon_kendra/errors/delete_faq_error.py` |

### client.faqs.describe_faq

- **Route**: `POST /#DescribeFaq`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_faq(x_amz_target: XAmzTargetDescribeFaqOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeFaqErrorBody]`
- **Error**: `DescribeFaqErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeFaqOrStr` | `amazon_kendra/models/enums/x_amz_target_describe_faq.py` |
| `DescribeFaqErrorBody` | `amazon_kendra/errors/describe_faq_error.py` |

### client.faqs.list_faqs

- **Route**: `POST /#ListFaqs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_faqs(x_amz_target: XAmzTargetListFaqsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFaqsErrorBody]`
- **Error**: `ListFaqsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFaqsOrStr` | `amazon_kendra/models/enums/x_amz_target_list_faqs.py` |
| `ListFaqsErrorBody` | `amazon_kendra/errors/list_faqs_error.py` |

