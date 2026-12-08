<!-- Generated file — do not edit; regenerated with the SDK. -->

# Documents — operations

Accessor: `client.documents` · Source: `amazon_kendra/apis/documents.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.documents.batch_delete_document

- **Route**: `POST /#BatchDeleteDocument`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_delete_document(x_amz_target: XAmzTargetAwsKendraFrontendServiceDocumentsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDeleteDocumentErrorBody]`
- **Error**: `BatchDeleteDocumentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKendraFrontendServiceDocumentsApiOrStr` | `amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_documents_api.py` |
| `BatchDeleteDocumentErrorBody` | `amazon_kendra/errors/batch_delete_document_error.py` |

### client.documents.batch_get_document_status

- **Route**: `POST /#BatchGetDocumentStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_document_status(x_amz_target: XAmzTargetBatchGetDocumentStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetDocumentStatusErrorBody]`
- **Error**: `BatchGetDocumentStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetDocumentStatusOrStr` | `amazon_kendra/models/enums/x_amz_target_batch_get_document_status.py` |
| `BatchGetDocumentStatusErrorBody` | `amazon_kendra/errors/batch_get_document_status_error.py` |

### client.documents.batch_put_document

- **Route**: `POST /#BatchPutDocument`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_put_document(x_amz_target: XAmzTargetBatchPutDocumentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchPutDocumentErrorBody]`
- **Error**: `BatchPutDocumentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchPutDocumentOrStr` | `amazon_kendra/models/enums/x_amz_target_batch_put_document.py` |
| `BatchPutDocumentErrorBody` | `amazon_kendra/errors/batch_put_document_error.py` |

