<!-- Generated file — do not edit; regenerated with the SDK. -->

# AccessControlConfiguration — operations

Accessor: `client.access_control_configuration` · Source: `amazon_kendra/apis/access_control_configuration.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.access_control_configuration.create_access_control_configuration

- **Route**: `POST /#CreateAccessControlConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_access_control_configuration(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAccessControlConfigurationErrorBody]`
- **Error**: `CreateAccessControlConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_kendra/models/enums/x_amz_target.py` |
| `CreateAccessControlConfigurationErrorBody` | `amazon_kendra/errors/create_access_control_configuration_error.py` |

### client.access_control_configuration.delete_access_control_configuration

- **Route**: `POST /#DeleteAccessControlConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_access_control_configuration(x_amz_target: XAmzTargetDeleteAccessControlConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAccessControlConfigurationErrorBody]`
- **Error**: `DeleteAccessControlConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteAccessControlConfigurationOrStr` | `amazon_kendra/models/enums/x_amz_target_delete_access_control_configuration.py` |
| `DeleteAccessControlConfigurationErrorBody` | `amazon_kendra/errors/delete_access_control_configuration_error.py` |

### client.access_control_configuration.describe_access_control_configuration

- **Route**: `POST /#DescribeAccessControlConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_access_control_configuration(x_amz_target: XAmzTargetDescribeAccessControlConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAccessControlConfigurationErrorBody]`
- **Error**: `DescribeAccessControlConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAccessControlConfigurationOrStr` | `amazon_kendra/models/enums/x_amz_target_describe_access_control_configuration.py` |
| `DescribeAccessControlConfigurationErrorBody` | `amazon_kendra/errors/describe_access_control_configuration_error.py` |

### client.access_control_configuration.list_access_control_configurations

- **Route**: `POST /#ListAccessControlConfigurations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_access_control_configurations(x_amz_target: XAmzTargetListAccessControlConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAccessControlConfigurationsErrorBody]`
- **Error**: `ListAccessControlConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAccessControlConfigurationsOrStr` | `amazon_kendra/models/enums/x_amz_target_list_access_control_configurations.py` |
| `ListAccessControlConfigurationsErrorBody` | `amazon_kendra/errors/list_access_control_configurations_error.py` |

### client.access_control_configuration.update_access_control_configuration

- **Route**: `POST /#UpdateAccessControlConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_access_control_configuration(x_amz_target: XAmzTargetUpdateAccessControlConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAccessControlConfigurationErrorBody]`
- **Error**: `UpdateAccessControlConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateAccessControlConfigurationOrStr` | `amazon_kendra/models/enums/x_amz_target_update_access_control_configuration.py` |
| `UpdateAccessControlConfigurationErrorBody` | `amazon_kendra/errors/update_access_control_configuration_error.py` |

