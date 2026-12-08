<!-- Generated file — do not edit; regenerated with the SDK. -->

# PrincipalMapping — operations

Accessor: `client.principal_mapping` · Source: `amazon_kendra/apis/principal_mapping.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.principal_mapping.delete_principal_mapping

- **Route**: `POST /#DeletePrincipalMapping`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_principal_mapping(x_amz_target: XAmzTargetAwsKendraFrontendServicePrincipalMappingApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePrincipalMappingErrorBody]`
- **Error**: `DeletePrincipalMappingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsKendraFrontendServicePrincipalMappingApiOrStr` | `amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_principal_mapping_api.py` |
| `DeletePrincipalMappingErrorBody` | `amazon_kendra/errors/delete_principal_mapping_error.py` |

### client.principal_mapping.describe_principal_mapping

- **Route**: `POST /#DescribePrincipalMapping`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_principal_mapping(x_amz_target: XAmzTargetDescribePrincipalMappingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribePrincipalMappingErrorBody]`
- **Error**: `DescribePrincipalMappingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribePrincipalMappingOrStr` | `amazon_kendra/models/enums/x_amz_target_describe_principal_mapping.py` |
| `DescribePrincipalMappingErrorBody` | `amazon_kendra/errors/describe_principal_mapping_error.py` |

### client.principal_mapping.put_principal_mapping

- **Route**: `POST /#PutPrincipalMapping`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_principal_mapping(x_amz_target: XAmzTargetPutPrincipalMappingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutPrincipalMappingErrorBody]`
- **Error**: `PutPrincipalMappingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutPrincipalMappingOrStr` | `amazon_kendra/models/enums/x_amz_target_put_principal_mapping.py` |
| `PutPrincipalMappingErrorBody` | `amazon_kendra/errors/put_principal_mapping_error.py` |

