# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonKendraClient](amazon_kendra/client.py)

## AccessControlConfiguration

> Source: [AccessControlConfiguration](amazon_kendra/apis/access_control_configuration.py)

<details>
<summary><code>def create_access_control_configuration(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateAccessControlConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an access configuration for your documents. This includes user and group access information for your documents. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents. You can use this to re-configure your existing document level access control without indexing all of your documents again. For example, your index contains top-secret company documents that only certain employees or users should access. One of these users leaves the company or switches to a team that should be blocked from accessing top-secret documents. The user still has access to top-secret documents because the user had access when your documents were previously indexed. You can create a specific access control configuration for the user with deny access. You can later update the access control configuration to allow access if the user returns to the company and re-joins the 'top-secret' team. You can re-configure access control for your documents as circumstances change. To apply your access control configuration to certain documents, you call the BatchPutDocument API with the AccessControlConfigurationId included in the Document

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_control_configuration.with_raw_response.create_access_control_configuration(
    XAmzTarget.AWS_KENDRA_FRONTEND_SERVICE_CREATE_ACCESS_CONTROL_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccessControlConfigurationErrorBody
```

**Async**

```python
result = await async_client.access_control_configuration.with_raw_response.create_access_control_configuration(
    XAmzTarget.AWS_KENDRA_FRONTEND_SERVICE_CREATE_ACCESS_CONTROL_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccessControlConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_kendra/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [CreateAccessControlConfigurationErrorBody](amazon_kendra/errors/create_access_control_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateAccessControlConfigurationErrorBody](amazon_kendra/errors/create_access_control_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_access_control_configuration(x_amz_target: XAmzTargetDeleteAccessControlConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAccessControlConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an access control configuration that you created for your documents in an index. This includes user and group access information for your documents. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_control_configuration.with_raw_response.delete_access_control_configuration(
    XAmzTargetDeleteAccessControlConfiguration.AWS_KENDRA_FRONTEND_SERVICE_DELETE_ACCESS_CONTROL_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessControlConfigurationErrorBody
```

**Async**

```python
result = await async_client.access_control_configuration.with_raw_response.delete_access_control_configuration(
    XAmzTargetDeleteAccessControlConfiguration.AWS_KENDRA_FRONTEND_SERVICE_DELETE_ACCESS_CONTROL_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessControlConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteAccessControlConfigurationOrStr](amazon_kendra/models/enums/x_amz_target_delete_access_control_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DeleteAccessControlConfigurationErrorBody](amazon_kendra/errors/delete_access_control_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAccessControlConfigurationErrorBody](amazon_kendra/errors/delete_access_control_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_access_control_configuration(x_amz_target: XAmzTargetDescribeAccessControlConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAccessControlConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about an access control configuration that you created for your documents in an index. This includes user and group access information for your documents. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_control_configuration.with_raw_response.describe_access_control_configuration(
    XAmzTargetDescribeAccessControlConfiguration.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_ACCESS_CONTROL_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAccessControlConfigurationErrorBody
```

**Async**

```python
result = await async_client.access_control_configuration.with_raw_response.describe_access_control_configuration(
    XAmzTargetDescribeAccessControlConfiguration.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_ACCESS_CONTROL_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAccessControlConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAccessControlConfigurationOrStr](amazon_kendra/models/enums/x_amz_target_describe_access_control_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DescribeAccessControlConfigurationErrorBody](amazon_kendra/errors/describe_access_control_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAccessControlConfigurationErrorBody](amazon_kendra/errors/describe_access_control_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_access_control_configurations(x_amz_target: XAmzTargetListAccessControlConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAccessControlConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists one or more access control configurations for an index. This includes user and group access information for your documents. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_control_configuration.with_raw_response.list_access_control_configurations(
    XAmzTargetListAccessControlConfigurations.AWS_KENDRA_FRONTEND_SERVICE_LIST_ACCESS_CONTROL_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccessControlConfigurationsErrorBody
```

**Async**

```python
result = await async_client.access_control_configuration.with_raw_response.list_access_control_configurations(
    XAmzTargetListAccessControlConfigurations.AWS_KENDRA_FRONTEND_SERVICE_LIST_ACCESS_CONTROL_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccessControlConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAccessControlConfigurationsOrStr](amazon_kendra/models/enums/x_amz_target_list_access_control_configurations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ListAccessControlConfigurationsErrorBody](amazon_kendra/errors/list_access_control_configurations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAccessControlConfigurationsErrorBody](amazon_kendra/errors/list_access_control_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_access_control_configuration(x_amz_target: XAmzTargetUpdateAccessControlConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAccessControlConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an access control configuration for your documents in an index. This includes user and group access information for your documents. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents. You can update an access control configuration you created without indexing all of your documents again. For example, your index contains top-secret company documents that only certain employees or users should access. You created an 'allow' access control configuration for one user who recently joined the 'top-secret' team, switching from a team with 'deny' access to top-secret documents. However, the user suddenly returns to their previous team and should no longer have access to top secret documents. You can update the access control configuration to re-configure access control for your documents as circumstances change. You call the BatchPutDocument API to apply the updated access control configuration, with the AccessControlConfigurationId included in the Document object. If you use an S3 bucket as a data source, you synchronize your data source to apply the AccessControlConfigurationId in the .metadata.json fi

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_control_configuration.with_raw_response.update_access_control_configuration(
    XAmzTargetUpdateAccessControlConfiguration.AWS_KENDRA_FRONTEND_SERVICE_UPDATE_ACCESS_CONTROL_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccessControlConfigurationErrorBody
```

**Async**

```python
result = await async_client.access_control_configuration.with_raw_response.update_access_control_configuration(
    XAmzTargetUpdateAccessControlConfiguration.AWS_KENDRA_FRONTEND_SERVICE_UPDATE_ACCESS_CONTROL_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccessControlConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateAccessControlConfigurationOrStr](amazon_kendra/models/enums/x_amz_target_update_access_control_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [UpdateAccessControlConfigurationErrorBody](amazon_kendra/errors/update_access_control_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAccessControlConfigurationErrorBody](amazon_kendra/errors/update_access_control_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DataSourceSyncJobApi

> Source: [DataSourceSyncJobApi](amazon_kendra/apis/data_source_sync_job_api.py)

<details>
<summary><code>def list_data_source_sync_jobs(x_amz_target: XAmzTargetAwsKendraFrontendServiceDataSourceSyncJobApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDataSourceSyncJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets statistics about synchronizing a data source connector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_source_sync_job_api.with_raw_response.list_data_source_sync_jobs(
    XAmzTargetAwsKendraFrontendServiceDataSourceSyncJobApi.AWS_KENDRA_FRONTEND_SERVICE_LIST_DATA_SOURCE_SYNC_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSourceSyncJobsErrorBody
```

**Async**

```python
result = await async_client.data_source_sync_job_api.with_raw_response.list_data_source_sync_jobs(
    XAmzTargetAwsKendraFrontendServiceDataSourceSyncJobApi.AWS_KENDRA_FRONTEND_SERVICE_LIST_DATA_SOURCE_SYNC_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSourceSyncJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKendraFrontendServiceDataSourceSyncJobApiOrStr](amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_data_source_sync_job_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ListDataSourceSyncJobsErrorBody](amazon_kendra/errors/list_data_source_sync_jobs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDataSourceSyncJobsErrorBody](amazon_kendra/errors/list_data_source_sync_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_data_source_sync_job(x_amz_target: XAmzTargetStartDataSourceSyncJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartDataSourceSyncJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a synchronization job for a data source connector. If a synchronization job is already in progress, Amazon Kendra returns a ResourceInUseException exception. Re-syncing your data source with your index after modifying, adding, or deleting documents from your data source respository could take up to an hour or more, depending on the number of documents to sync.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_source_sync_job_api.with_raw_response.start_data_source_sync_job(
    XAmzTargetStartDataSourceSyncJob.AWS_KENDRA_FRONTEND_SERVICE_START_DATA_SOURCE_SYNC_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDataSourceSyncJobErrorBody
```

**Async**

```python
result = await async_client.data_source_sync_job_api.with_raw_response.start_data_source_sync_job(
    XAmzTargetStartDataSourceSyncJob.AWS_KENDRA_FRONTEND_SERVICE_START_DATA_SOURCE_SYNC_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDataSourceSyncJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartDataSourceSyncJobOrStr](amazon_kendra/models/enums/x_amz_target_start_data_source_sync_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [StartDataSourceSyncJobErrorBody](amazon_kendra/errors/start_data_source_sync_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartDataSourceSyncJobErrorBody](amazon_kendra/errors/start_data_source_sync_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_data_source_sync_job(x_amz_target: XAmzTargetStopDataSourceSyncJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopDataSourceSyncJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a synchronization job that is currently running. You can't stop a scheduled synchronization job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_source_sync_job_api.with_raw_response.stop_data_source_sync_job(
    XAmzTargetStopDataSourceSyncJob.AWS_KENDRA_FRONTEND_SERVICE_STOP_DATA_SOURCE_SYNC_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDataSourceSyncJobErrorBody
```

**Async**

```python
result = await async_client.data_source_sync_job_api.with_raw_response.stop_data_source_sync_job(
    XAmzTargetStopDataSourceSyncJob.AWS_KENDRA_FRONTEND_SERVICE_STOP_DATA_SOURCE_SYNC_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDataSourceSyncJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopDataSourceSyncJobOrStr](amazon_kendra/models/enums/x_amz_target_stop_data_source_sync_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [StopDataSourceSyncJobErrorBody](amazon_kendra/errors/stop_data_source_sync_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopDataSourceSyncJobErrorBody](amazon_kendra/errors/stop_data_source_sync_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DataSources

> Source: [DataSources](amazon_kendra/apis/data_sources.py)

<details>
<summary><code>def create_data_source(x_amz_target: XAmzTargetAwsKendraFrontendServiceDataSourcesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a data source connector that you want to use with an Amazon Kendra index. You specify a name, data source connector type and description for your data source. You also specify configuration information for the data source connector. CreateDataSource is a synchronous operation. The operation returns 200 if the data source was successfully created. Otherwise, an exception is raised. For an example of creating an index and data source using the Python SDK, see Getting started with Python SDK. For an example of creating an index and data source using the Java SDK, see Getting started with Java SDK.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_sources.with_raw_response.create_data_source(
    XAmzTargetAwsKendraFrontendServiceDataSourcesApi.AWS_KENDRA_FRONTEND_SERVICE_CREATE_DATA_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataSourceErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.create_data_source(
    XAmzTargetAwsKendraFrontendServiceDataSourcesApi.AWS_KENDRA_FRONTEND_SERVICE_CREATE_DATA_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKendraFrontendServiceDataSourcesApiOrStr](amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_data_sources_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [CreateDataSourceErrorBody](amazon_kendra/errors/create_data_source_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDataSourceErrorBody](amazon_kendra/errors/create_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_data_source(x_amz_target: XAmzTargetDeleteDataSourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Amazon Kendra data source connector. An exception is not thrown if the data source is already being deleted. While the data source is being deleted, the Status field returned by a call to the DescribeDataSource API is set to DELETING. For more information, see Deleting Data Sources. Deleting an entire data source or re-syncing your index after deleting specific documents from a data source could take up to an hour or more, depending on the number of documents you want to delete.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_sources.with_raw_response.delete_data_source(
    XAmzTargetDeleteDataSource.AWS_KENDRA_FRONTEND_SERVICE_DELETE_DATA_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataSourceErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.delete_data_source(
    XAmzTargetDeleteDataSource.AWS_KENDRA_FRONTEND_SERVICE_DELETE_DATA_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDataSourceOrStr](amazon_kendra/models/enums/x_amz_target_delete_data_source.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DeleteDataSourceErrorBody](amazon_kendra/errors/delete_data_source_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDataSourceErrorBody](amazon_kendra/errors/delete_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_data_source(x_amz_target: XAmzTargetDescribeDataSourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about an Amazon Kendra data source connector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_sources.with_raw_response.describe_data_source(
    XAmzTargetDescribeDataSource.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_DATA_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDataSourceErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.describe_data_source(
    XAmzTargetDescribeDataSource.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_DATA_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDataSourceOrStr](amazon_kendra/models/enums/x_amz_target_describe_data_source.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DescribeDataSourceErrorBody](amazon_kendra/errors/describe_data_source_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDataSourceErrorBody](amazon_kendra/errors/describe_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_data_source_sync_jobs2(x_amz_target: XAmzTargetListDataSourceSyncJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDataSourceSyncJobs2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets statistics about synchronizing a data source connector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_sources.with_raw_response.list_data_source_sync_jobs2(
    XAmzTargetListDataSourceSyncJobs.AWS_KENDRA_FRONTEND_SERVICE_LIST_DATA_SOURCE_SYNC_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSourceSyncJobs2ErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.list_data_source_sync_jobs2(
    XAmzTargetListDataSourceSyncJobs.AWS_KENDRA_FRONTEND_SERVICE_LIST_DATA_SOURCE_SYNC_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSourceSyncJobs2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDataSourceSyncJobsOrStr](amazon_kendra/models/enums/x_amz_target_list_data_source_sync_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ListDataSourceSyncJobs2ErrorBody](amazon_kendra/errors/list_data_source_sync_jobs2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDataSourceSyncJobs2ErrorBody](amazon_kendra/errors/list_data_source_sync_jobs2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_data_sources(x_amz_target: XAmzTargetListDataSourcesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDataSourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the data source connectors that you have created.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_sources.with_raw_response.list_data_sources(
    XAmzTargetListDataSources.AWS_KENDRA_FRONTEND_SERVICE_LIST_DATA_SOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSourcesErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.list_data_sources(
    XAmzTargetListDataSources.AWS_KENDRA_FRONTEND_SERVICE_LIST_DATA_SOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDataSourcesOrStr](amazon_kendra/models/enums/x_amz_target_list_data_sources.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ListDataSourcesErrorBody](amazon_kendra/errors/list_data_sources_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDataSourcesErrorBody](amazon_kendra/errors/list_data_sources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_data_source_sync_job2(x_amz_target: XAmzTargetStartDataSourceSyncJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartDataSourceSyncJob2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a synchronization job for a data source connector. If a synchronization job is already in progress, Amazon Kendra returns a ResourceInUseException exception. Re-syncing your data source with your index after modifying, adding, or deleting documents from your data source respository could take up to an hour or more, depending on the number of documents to sync.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_sources.with_raw_response.start_data_source_sync_job2(
    XAmzTargetStartDataSourceSyncJob.AWS_KENDRA_FRONTEND_SERVICE_START_DATA_SOURCE_SYNC_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDataSourceSyncJob2ErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.start_data_source_sync_job2(
    XAmzTargetStartDataSourceSyncJob.AWS_KENDRA_FRONTEND_SERVICE_START_DATA_SOURCE_SYNC_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDataSourceSyncJob2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartDataSourceSyncJobOrStr](amazon_kendra/models/enums/x_amz_target_start_data_source_sync_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [StartDataSourceSyncJob2ErrorBody](amazon_kendra/errors/start_data_source_sync_job2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartDataSourceSyncJob2ErrorBody](amazon_kendra/errors/start_data_source_sync_job2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_data_source(x_amz_target: XAmzTargetUpdateDataSourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an Amazon Kendra data source connector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_sources.with_raw_response.update_data_source(
    XAmzTargetUpdateDataSource.AWS_KENDRA_FRONTEND_SERVICE_UPDATE_DATA_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDataSourceErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.update_data_source(
    XAmzTargetUpdateDataSource.AWS_KENDRA_FRONTEND_SERVICE_UPDATE_DATA_SOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDataSourceOrStr](amazon_kendra/models/enums/x_amz_target_update_data_source.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [UpdateDataSourceErrorBody](amazon_kendra/errors/update_data_source_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDataSourceErrorBody](amazon_kendra/errors/update_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Documents

> Source: [Documents](amazon_kendra/apis/documents.py)

<details>
<summary><code>def batch_delete_document(x_amz_target: XAmzTargetAwsKendraFrontendServiceDocumentsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchDeleteDocumentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more documents from an index. The documents must have been added with the BatchPutDocument API. The documents are deleted asynchronously. You can see the progress of the deletion by using Amazon Web Services CloudWatch. Any error messages related to the processing of the batch are sent to your Amazon Web Services CloudWatch log. You can also use the BatchGetDocumentStatus API to monitor the progress of deleting your documents. Deleting documents from an index using BatchDeleteDocument could take up to an hour or more, depending on the number of documents you want to delete.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.documents.with_raw_response.batch_delete_document(
    XAmzTargetAwsKendraFrontendServiceDocumentsApi.AWS_KENDRA_FRONTEND_SERVICE_BATCH_DELETE_DOCUMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteDocumentErrorBody
```

**Async**

```python
result = await async_client.documents.with_raw_response.batch_delete_document(
    XAmzTargetAwsKendraFrontendServiceDocumentsApi.AWS_KENDRA_FRONTEND_SERVICE_BATCH_DELETE_DOCUMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteDocumentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKendraFrontendServiceDocumentsApiOrStr](amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_documents_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [BatchDeleteDocumentErrorBody](amazon_kendra/errors/batch_delete_document_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchDeleteDocumentErrorBody](amazon_kendra/errors/batch_delete_document_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_document_status(x_amz_target: XAmzTargetBatchGetDocumentStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetDocumentStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the indexing status for one or more documents submitted with the BatchPutDocument API. When you use the BatchPutDocument API, documents are indexed asynchronously. You can use the BatchGetDocumentStatus API to get the current status of a list of documents so that you can determine if they have been successfully indexed. You can also use the BatchGetDocumentStatus API to check the status of the BatchDeleteDocument API. When a document is deleted from the index, Amazon Kendra returns NOT_FOUND as the status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.documents.with_raw_response.batch_get_document_status(
    XAmzTargetBatchGetDocumentStatus.AWS_KENDRA_FRONTEND_SERVICE_BATCH_GET_DOCUMENT_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetDocumentStatusErrorBody
```

**Async**

```python
result = await async_client.documents.with_raw_response.batch_get_document_status(
    XAmzTargetBatchGetDocumentStatus.AWS_KENDRA_FRONTEND_SERVICE_BATCH_GET_DOCUMENT_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetDocumentStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetDocumentStatusOrStr](amazon_kendra/models/enums/x_amz_target_batch_get_document_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [BatchGetDocumentStatusErrorBody](amazon_kendra/errors/batch_get_document_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetDocumentStatusErrorBody](amazon_kendra/errors/batch_get_document_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_put_document(x_amz_target: XAmzTargetBatchPutDocumentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchPutDocumentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more documents to an index. The BatchPutDocument API enables you to ingest inline documents or a set of documents stored in an Amazon S3 bucket. Use this API to ingest your text and unstructured text into an index, add custom attributes to the documents, and to attach an access control list to the documents added to the index. The documents are indexed asynchronously. You can see the progress of the batch using Amazon Web Services CloudWatch. Any error messages related to processing the batch are sent to your Amazon Web Services CloudWatch log. You can also use the BatchGetDocumentStatus API to monitor the progress of indexing your documents. For an example of ingesting inline documents using Python and Java SDKs, see Adding files directly to an index.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.documents.with_raw_response.batch_put_document(
    XAmzTargetBatchPutDocument.AWS_KENDRA_FRONTEND_SERVICE_BATCH_PUT_DOCUMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchPutDocumentErrorBody
```

**Async**

```python
result = await async_client.documents.with_raw_response.batch_put_document(
    XAmzTargetBatchPutDocument.AWS_KENDRA_FRONTEND_SERVICE_BATCH_PUT_DOCUMENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchPutDocumentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchPutDocumentOrStr](amazon_kendra/models/enums/x_amz_target_batch_put_document.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [BatchPutDocumentErrorBody](amazon_kendra/errors/batch_put_document_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchPutDocumentErrorBody](amazon_kendra/errors/batch_put_document_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Experience

> Source: [Experience](amazon_kendra/apis/experience.py)

<details>
<summary><code>def create_experience(x_amz_target: XAmzTargetAwsKendraFrontendServiceExperienceApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateExperienceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon Kendra experience such as a search application. For more information on creating a search application experience, including using the Python and Java SDKs, see Building a search experience with no code.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.experience.with_raw_response.create_experience(
    XAmzTargetAwsKendraFrontendServiceExperienceApi.AWS_KENDRA_FRONTEND_SERVICE_CREATE_EXPERIENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateExperienceErrorBody
```

**Async**

```python
result = await async_client.experience.with_raw_response.create_experience(
    XAmzTargetAwsKendraFrontendServiceExperienceApi.AWS_KENDRA_FRONTEND_SERVICE_CREATE_EXPERIENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateExperienceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKendraFrontendServiceExperienceApiOrStr](amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_experience_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [CreateExperienceErrorBody](amazon_kendra/errors/create_experience_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateExperienceErrorBody](amazon_kendra/errors/create_experience_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_experience(x_amz_target: XAmzTargetDeleteExperienceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteExperienceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes your Amazon Kendra experience such as a search application. For more information on creating a search application experience, see Building a search experience with no code.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.experience.with_raw_response.delete_experience(
    XAmzTargetDeleteExperience.AWS_KENDRA_FRONTEND_SERVICE_DELETE_EXPERIENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteExperienceErrorBody
```

**Async**

```python
result = await async_client.experience.with_raw_response.delete_experience(
    XAmzTargetDeleteExperience.AWS_KENDRA_FRONTEND_SERVICE_DELETE_EXPERIENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteExperienceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteExperienceOrStr](amazon_kendra/models/enums/x_amz_target_delete_experience.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DeleteExperienceErrorBody](amazon_kendra/errors/delete_experience_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteExperienceErrorBody](amazon_kendra/errors/delete_experience_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_experience(x_amz_target: XAmzTargetDescribeExperienceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeExperienceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about your Amazon Kendra experience such as a search application. For more information on creating a search application experience, see Building a search experience with no code.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.experience.with_raw_response.describe_experience(
    XAmzTargetDescribeExperience.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_EXPERIENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeExperienceErrorBody
```

**Async**

```python
result = await async_client.experience.with_raw_response.describe_experience(
    XAmzTargetDescribeExperience.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_EXPERIENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeExperienceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeExperienceOrStr](amazon_kendra/models/enums/x_amz_target_describe_experience.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DescribeExperienceErrorBody](amazon_kendra/errors/describe_experience_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeExperienceErrorBody](amazon_kendra/errors/describe_experience_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_experiences(x_amz_target: XAmzTargetListExperiencesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListExperiencesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists one or more Amazon Kendra experiences. You can create an Amazon Kendra experience such as a search application. For more information on creating a search application experience, see Building a search experience with no code.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.experience.with_raw_response.list_experiences(
    XAmzTargetListExperiences.AWS_KENDRA_FRONTEND_SERVICE_LIST_EXPERIENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExperiencesErrorBody
```

**Async**

```python
result = await async_client.experience.with_raw_response.list_experiences(
    XAmzTargetListExperiences.AWS_KENDRA_FRONTEND_SERVICE_LIST_EXPERIENCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExperiencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListExperiencesOrStr](amazon_kendra/models/enums/x_amz_target_list_experiences.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ListExperiencesErrorBody](amazon_kendra/errors/list_experiences_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListExperiencesErrorBody](amazon_kendra/errors/list_experiences_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_experience(x_amz_target: XAmzTargetUpdateExperienceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateExperienceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates your Amazon Kendra experience such as a search application. For more information on creating a search application experience, see Building a search experience with no code.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.experience.with_raw_response.update_experience(
    XAmzTargetUpdateExperience.AWS_KENDRA_FRONTEND_SERVICE_UPDATE_EXPERIENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateExperienceErrorBody
```

**Async**

```python
result = await async_client.experience.with_raw_response.update_experience(
    XAmzTargetUpdateExperience.AWS_KENDRA_FRONTEND_SERVICE_UPDATE_EXPERIENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateExperienceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateExperienceOrStr](amazon_kendra/models/enums/x_amz_target_update_experience.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [UpdateExperienceErrorBody](amazon_kendra/errors/update_experience_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateExperienceErrorBody](amazon_kendra/errors/update_experience_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Faqs

> Source: [Faqs](amazon_kendra/apis/faqs.py)

<details>
<summary><code>def create_faq(x_amz_target: XAmzTargetAwsKendraFrontendServiceFaqsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateFaqErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a set of frequently ask questions (FAQs) using a specified FAQ file stored in an Amazon S3 bucket. Adding FAQs to an index is an asynchronous operation. For an example of adding an FAQ to an index using Python and Java SDKs, see Using your FAQ file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.faqs.with_raw_response.create_faq(
    XAmzTargetAwsKendraFrontendServiceFaqsApi.AWS_KENDRA_FRONTEND_SERVICE_CREATE_FAQ
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFaqErrorBody
```

**Async**

```python
result = await async_client.faqs.with_raw_response.create_faq(
    XAmzTargetAwsKendraFrontendServiceFaqsApi.AWS_KENDRA_FRONTEND_SERVICE_CREATE_FAQ
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFaqErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKendraFrontendServiceFaqsApiOrStr](amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_faqs_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [CreateFaqErrorBody](amazon_kendra/errors/create_faq_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateFaqErrorBody](amazon_kendra/errors/create_faq_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_faq(x_amz_target: XAmzTargetDeleteFaqOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteFaqErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a FAQ from an index.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.faqs.with_raw_response.delete_faq(XAmzTargetDeleteFaq.AWS_KENDRA_FRONTEND_SERVICE_DELETE_FAQ)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFaqErrorBody
```

**Async**

```python
result = await async_client.faqs.with_raw_response.delete_faq(
    XAmzTargetDeleteFaq.AWS_KENDRA_FRONTEND_SERVICE_DELETE_FAQ
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFaqErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteFaqOrStr](amazon_kendra/models/enums/x_amz_target_delete_faq.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DeleteFaqErrorBody](amazon_kendra/errors/delete_faq_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteFaqErrorBody](amazon_kendra/errors/delete_faq_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_faq(x_amz_target: XAmzTargetDescribeFaqOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFaqErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a FAQ.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.faqs.with_raw_response.describe_faq(XAmzTargetDescribeFaq.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_FAQ)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFaqErrorBody
```

**Async**

```python
result = await async_client.faqs.with_raw_response.describe_faq(
    XAmzTargetDescribeFaq.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_FAQ
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFaqErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFaqOrStr](amazon_kendra/models/enums/x_amz_target_describe_faq.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DescribeFaqErrorBody](amazon_kendra/errors/describe_faq_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFaqErrorBody](amazon_kendra/errors/describe_faq_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_faqs(x_amz_target: XAmzTargetListFaqsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListFaqsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of FAQs associated with an index.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.faqs.with_raw_response.list_faqs(XAmzTargetListFaqs.AWS_KENDRA_FRONTEND_SERVICE_LIST_FAQS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFaqsErrorBody
```

**Async**

```python
result = await async_client.faqs.with_raw_response.list_faqs(XAmzTargetListFaqs.AWS_KENDRA_FRONTEND_SERVICE_LIST_FAQS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFaqsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListFaqsOrStr](amazon_kendra/models/enums/x_amz_target_list_faqs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ListFaqsErrorBody](amazon_kendra/errors/list_faqs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListFaqsErrorBody](amazon_kendra/errors/list_faqs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## FeaturedResultsSetApi

> Source: [FeaturedResultsSetApi](amazon_kendra/apis/featured_results_set_api.py)

<details>
<summary><code>def batch_delete_featured_results_set(x_amz_target: XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchDeleteFeaturedResultsSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more sets of featured results. Features results are placed above all other results for certain queries. If there's an exact match of a query, then one or more specific documents are featured in the search results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.featured_results_set_api.with_raw_response.batch_delete_featured_results_set(
    XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApi.AWS_KENDRA_FRONTEND_SERVICE_BATCH_DELETE_FEATURED_RESULTS_SET,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteFeaturedResultsSetErrorBody
```

**Async**

```python
result = await async_client.featured_results_set_api.with_raw_response.batch_delete_featured_results_set(
    XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApi.AWS_KENDRA_FRONTEND_SERVICE_BATCH_DELETE_FEATURED_RESULTS_SET,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteFeaturedResultsSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApiOrStr](amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_featured_results_set_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [BatchDeleteFeaturedResultsSetErrorBody](amazon_kendra/errors/batch_delete_featured_results_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchDeleteFeaturedResultsSetErrorBody](amazon_kendra/errors/batch_delete_featured_results_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_featured_results_set(x_amz_target: XAmzTargetCreateFeaturedResultsSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateFeaturedResultsSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a set of featured results to display at the top of the search results page. Featured results are placed above all other results for certain queries. You map specific queries to specific documents for featuring in the results. If a query contains an exact match, then one or more specific documents are featured in the search results. You can create up to 50 sets of featured results per index. You can request to increase this limit by contacting Support.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.featured_results_set_api.with_raw_response.create_featured_results_set(
    XAmzTargetCreateFeaturedResultsSet.AWS_KENDRA_FRONTEND_SERVICE_CREATE_FEATURED_RESULTS_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFeaturedResultsSetErrorBody
```

**Async**

```python
result = await async_client.featured_results_set_api.with_raw_response.create_featured_results_set(
    XAmzTargetCreateFeaturedResultsSet.AWS_KENDRA_FRONTEND_SERVICE_CREATE_FEATURED_RESULTS_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFeaturedResultsSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateFeaturedResultsSetOrStr](amazon_kendra/models/enums/x_amz_target_create_featured_results_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [CreateFeaturedResultsSetErrorBody](amazon_kendra/errors/create_featured_results_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateFeaturedResultsSetErrorBody](amazon_kendra/errors/create_featured_results_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_featured_results_set(x_amz_target: XAmzTargetDescribeFeaturedResultsSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeFeaturedResultsSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a set of featured results. Features results are placed above all other results for certain queries. If there's an exact match of a query, then one or more specific documents are featured in the search results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.featured_results_set_api.with_raw_response.describe_featured_results_set(
    XAmzTargetDescribeFeaturedResultsSet.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_FEATURED_RESULTS_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFeaturedResultsSetErrorBody
```

**Async**

```python
result = await async_client.featured_results_set_api.with_raw_response.describe_featured_results_set(
    XAmzTargetDescribeFeaturedResultsSet.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_FEATURED_RESULTS_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeFeaturedResultsSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeFeaturedResultsSetOrStr](amazon_kendra/models/enums/x_amz_target_describe_featured_results_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DescribeFeaturedResultsSetErrorBody](amazon_kendra/errors/describe_featured_results_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeFeaturedResultsSetErrorBody](amazon_kendra/errors/describe_featured_results_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_featured_results_sets(x_amz_target: XAmzTargetListFeaturedResultsSetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListFeaturedResultsSetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all your sets of featured results for a given index. Features results are placed above all other results for certain queries. If there's an exact match of a query, then one or more specific documents are featured in the search results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.featured_results_set_api.with_raw_response.list_featured_results_sets(
    XAmzTargetListFeaturedResultsSets.AWS_KENDRA_FRONTEND_SERVICE_LIST_FEATURED_RESULTS_SETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFeaturedResultsSetsErrorBody
```

**Async**

```python
result = await async_client.featured_results_set_api.with_raw_response.list_featured_results_sets(
    XAmzTargetListFeaturedResultsSets.AWS_KENDRA_FRONTEND_SERVICE_LIST_FEATURED_RESULTS_SETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFeaturedResultsSetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListFeaturedResultsSetsOrStr](amazon_kendra/models/enums/x_amz_target_list_featured_results_sets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ListFeaturedResultsSetsErrorBody](amazon_kendra/errors/list_featured_results_sets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListFeaturedResultsSetsErrorBody](amazon_kendra/errors/list_featured_results_sets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_featured_results_set(x_amz_target: XAmzTargetUpdateFeaturedResultsSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateFeaturedResultsSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a set of featured results. Features results are placed above all other results for certain queries. You map specific queries to specific documents for featuring in the results. If a query contains an exact match of a query, then one or more specific documents are featured in the search results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.featured_results_set_api.with_raw_response.update_featured_results_set(
    XAmzTargetUpdateFeaturedResultsSet.AWS_KENDRA_FRONTEND_SERVICE_UPDATE_FEATURED_RESULTS_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFeaturedResultsSetErrorBody
```

**Async**

```python
result = await async_client.featured_results_set_api.with_raw_response.update_featured_results_set(
    XAmzTargetUpdateFeaturedResultsSet.AWS_KENDRA_FRONTEND_SERVICE_UPDATE_FEATURED_RESULTS_SET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFeaturedResultsSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateFeaturedResultsSetOrStr](amazon_kendra/models/enums/x_amz_target_update_featured_results_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [UpdateFeaturedResultsSetErrorBody](amazon_kendra/errors/update_featured_results_set_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateFeaturedResultsSetErrorBody](amazon_kendra/errors/update_featured_results_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Indexes

> Source: [Indexes](amazon_kendra/apis/indexes.py)

<details>
<summary><code>def create_index(x_amz_target: XAmzTargetAwsKendraFrontendServiceIndexesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateIndexErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon Kendra index. Index creation is an asynchronous API. To determine if index creation has completed, check the Status field returned from a call to DescribeIndex. The Status field is set to ACTIVE when the index is ready to use. Once the index is active, you can index your documents using the BatchPutDocument API or using one of the supported data sources. For an example of creating an index and data source using the Python SDK, see Getting started with Python SDK. For an example of creating an index and data source using the Java SDK, see Getting started with Java SDK.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.indexes.with_raw_response.create_index(
    XAmzTargetAwsKendraFrontendServiceIndexesApi.AWS_KENDRA_FRONTEND_SERVICE_CREATE_INDEX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIndexErrorBody
```

**Async**

```python
result = await async_client.indexes.with_raw_response.create_index(
    XAmzTargetAwsKendraFrontendServiceIndexesApi.AWS_KENDRA_FRONTEND_SERVICE_CREATE_INDEX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIndexErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKendraFrontendServiceIndexesApiOrStr](amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_indexes_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [CreateIndexErrorBody](amazon_kendra/errors/create_index_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateIndexErrorBody](amazon_kendra/errors/create_index_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_index(x_amz_target: XAmzTargetDeleteIndexOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteIndexErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Amazon Kendra index. An exception is not thrown if the index is already being deleted. While the index is being deleted, the Status field returned by a call to the DescribeIndex API is set to DELETING.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.indexes.with_raw_response.delete_index(XAmzTargetDeleteIndex.AWS_KENDRA_FRONTEND_SERVICE_DELETE_INDEX)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIndexErrorBody
```

**Async**

```python
result = await async_client.indexes.with_raw_response.delete_index(
    XAmzTargetDeleteIndex.AWS_KENDRA_FRONTEND_SERVICE_DELETE_INDEX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIndexErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteIndexOrStr](amazon_kendra/models/enums/x_amz_target_delete_index.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DeleteIndexErrorBody](amazon_kendra/errors/delete_index_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteIndexErrorBody](amazon_kendra/errors/delete_index_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_index(x_amz_target: XAmzTargetDescribeIndexOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeIndexErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about an Amazon Kendra index.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.indexes.with_raw_response.describe_index(
    XAmzTargetDescribeIndex.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_INDEX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIndexErrorBody
```

**Async**

```python
result = await async_client.indexes.with_raw_response.describe_index(
    XAmzTargetDescribeIndex.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_INDEX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIndexErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeIndexOrStr](amazon_kendra/models/enums/x_amz_target_describe_index.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DescribeIndexErrorBody](amazon_kendra/errors/describe_index_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeIndexErrorBody](amazon_kendra/errors/describe_index_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_index(x_amz_target: XAmzTargetUpdateIndexOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateIndexErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an Amazon Kendra index.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.indexes.with_raw_response.update_index(XAmzTargetUpdateIndex.AWS_KENDRA_FRONTEND_SERVICE_UPDATE_INDEX)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIndexErrorBody
```

**Async**

```python
result = await async_client.indexes.with_raw_response.update_index(
    XAmzTargetUpdateIndex.AWS_KENDRA_FRONTEND_SERVICE_UPDATE_INDEX
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIndexErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateIndexOrStr](amazon_kendra/models/enums/x_amz_target_update_index.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [UpdateIndexErrorBody](amazon_kendra/errors/update_index_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateIndexErrorBody](amazon_kendra/errors/update_index_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_kendra/apis/operations.py)

<details>
<summary><code>def associate_entities_to_experience(x_amz_target: XAmzTargetAssociateEntitiesToExperienceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateEntitiesToExperienceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Grants users or groups in your IAM Identity Center identity source access to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information on creating a search application experience, see Building a search experience with no code.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.associate_entities_to_experience(
    XAmzTargetAssociateEntitiesToExperience.AWS_KENDRA_FRONTEND_SERVICE_ASSOCIATE_ENTITIES_TO_EXPERIENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateEntitiesToExperienceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.associate_entities_to_experience(
    XAmzTargetAssociateEntitiesToExperience.AWS_KENDRA_FRONTEND_SERVICE_ASSOCIATE_ENTITIES_TO_EXPERIENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateEntitiesToExperienceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAssociateEntitiesToExperienceOrStr](amazon_kendra/models/enums/x_amz_target_associate_entities_to_experience.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [AssociateEntitiesToExperienceErrorBody](amazon_kendra/errors/associate_entities_to_experience_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateEntitiesToExperienceErrorBody](amazon_kendra/errors/associate_entities_to_experience_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_personas_to_entities(x_amz_target: XAmzTargetAssociatePersonasToEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociatePersonasToEntitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Defines the specific permissions of users or groups in your IAM Identity Center identity source with access to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information on creating a search application experience, see Building a search experience with no code.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.associate_personas_to_entities(
    XAmzTargetAssociatePersonasToEntities.AWS_KENDRA_FRONTEND_SERVICE_ASSOCIATE_PERSONAS_TO_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociatePersonasToEntitiesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.associate_personas_to_entities(
    XAmzTargetAssociatePersonasToEntities.AWS_KENDRA_FRONTEND_SERVICE_ASSOCIATE_PERSONAS_TO_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociatePersonasToEntitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAssociatePersonasToEntitiesOrStr](amazon_kendra/models/enums/x_amz_target_associate_personas_to_entities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [AssociatePersonasToEntitiesErrorBody](amazon_kendra/errors/associate_personas_to_entities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociatePersonasToEntitiesErrorBody](amazon_kendra/errors/associate_personas_to_entities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_document_status2(x_amz_target: XAmzTargetBatchGetDocumentStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetDocumentStatus2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the indexing status for one or more documents submitted with the BatchPutDocument API. When you use the BatchPutDocument API, documents are indexed asynchronously. You can use the BatchGetDocumentStatus API to get the current status of a list of documents so that you can determine if they have been successfully indexed. You can also use the BatchGetDocumentStatus API to check the status of the BatchDeleteDocument API. When a document is deleted from the index, Amazon Kendra returns NOT_FOUND as the status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_get_document_status2(
    XAmzTargetBatchGetDocumentStatus.AWS_KENDRA_FRONTEND_SERVICE_BATCH_GET_DOCUMENT_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetDocumentStatus2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_get_document_status2(
    XAmzTargetBatchGetDocumentStatus.AWS_KENDRA_FRONTEND_SERVICE_BATCH_GET_DOCUMENT_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetDocumentStatus2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetDocumentStatusOrStr](amazon_kendra/models/enums/x_amz_target_batch_get_document_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [BatchGetDocumentStatus2ErrorBody](amazon_kendra/errors/batch_get_document_status2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetDocumentStatus2ErrorBody](amazon_kendra/errors/batch_get_document_status2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def clear_query_suggestions(x_amz_target: XAmzTargetAwsKendraFrontendServiceOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ClearQuerySuggestionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Clears existing query suggestions from an index. This deletes existing suggestions only, not the queries in the query log. After you clear suggestions, Amazon Kendra learns new suggestions based on new queries added to the query log from the time you cleared suggestions. If you do not see any new suggestions, then please allow Amazon Kendra to collect enough queries to learn new suggestions. ClearQuerySuggestions is currently not supported in the Amazon Web Services GovCloud (US-West) region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.clear_query_suggestions(
    XAmzTargetAwsKendraFrontendServiceOperationsApi.AWS_KENDRA_FRONTEND_SERVICE_CLEAR_QUERY_SUGGESTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ClearQuerySuggestionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.clear_query_suggestions(
    XAmzTargetAwsKendraFrontendServiceOperationsApi.AWS_KENDRA_FRONTEND_SERVICE_CLEAR_QUERY_SUGGESTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ClearQuerySuggestionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKendraFrontendServiceOperationsApiOrStr](amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ClearQuerySuggestionsErrorBody](amazon_kendra/errors/clear_query_suggestions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ClearQuerySuggestionsErrorBody](amazon_kendra/errors/clear_query_suggestions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_query_suggestions_config(x_amz_target: XAmzTargetDescribeQuerySuggestionsConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeQuerySuggestionsConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information on the settings of query suggestions for an index. This is used to check the current settings applied to query suggestions. DescribeQuerySuggestionsConfig is currently not supported in the Amazon Web Services GovCloud (US-West) region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_query_suggestions_config(
    XAmzTargetDescribeQuerySuggestionsConfig.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_QUERY_SUGGESTIONS_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeQuerySuggestionsConfigErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_query_suggestions_config(
    XAmzTargetDescribeQuerySuggestionsConfig.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_QUERY_SUGGESTIONS_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeQuerySuggestionsConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeQuerySuggestionsConfigOrStr](amazon_kendra/models/enums/x_amz_target_describe_query_suggestions_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DescribeQuerySuggestionsConfigErrorBody](amazon_kendra/errors/describe_query_suggestions_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeQuerySuggestionsConfigErrorBody](amazon_kendra/errors/describe_query_suggestions_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_entities_from_experience(x_amz_target: XAmzTargetDisassociateEntitiesFromExperienceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateEntitiesFromExperienceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Prevents users or groups in your IAM Identity Center identity source from accessing your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information on creating a search application experience, see Building a search experience with no code.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disassociate_entities_from_experience(
    XAmzTargetDisassociateEntitiesFromExperience.AWS_KENDRA_FRONTEND_SERVICE_DISASSOCIATE_ENTITIES_FROM_EXPERIENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateEntitiesFromExperienceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disassociate_entities_from_experience(
    XAmzTargetDisassociateEntitiesFromExperience.AWS_KENDRA_FRONTEND_SERVICE_DISASSOCIATE_ENTITIES_FROM_EXPERIENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateEntitiesFromExperienceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateEntitiesFromExperienceOrStr](amazon_kendra/models/enums/x_amz_target_disassociate_entities_from_experience.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DisassociateEntitiesFromExperienceErrorBody](amazon_kendra/errors/disassociate_entities_from_experience_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateEntitiesFromExperienceErrorBody](amazon_kendra/errors/disassociate_entities_from_experience_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_personas_from_entities(x_amz_target: XAmzTargetDisassociatePersonasFromEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociatePersonasFromEntitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specific permissions of users or groups in your IAM Identity Center identity source with access to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information on creating a search application experience, see Building a search experience with no code.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disassociate_personas_from_entities(
    XAmzTargetDisassociatePersonasFromEntities.AWS_KENDRA_FRONTEND_SERVICE_DISASSOCIATE_PERSONAS_FROM_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociatePersonasFromEntitiesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disassociate_personas_from_entities(
    XAmzTargetDisassociatePersonasFromEntities.AWS_KENDRA_FRONTEND_SERVICE_DISASSOCIATE_PERSONAS_FROM_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociatePersonasFromEntitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociatePersonasFromEntitiesOrStr](amazon_kendra/models/enums/x_amz_target_disassociate_personas_from_entities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DisassociatePersonasFromEntitiesErrorBody](amazon_kendra/errors/disassociate_personas_from_entities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociatePersonasFromEntitiesErrorBody](amazon_kendra/errors/disassociate_personas_from_entities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_snapshots(x_amz_target: XAmzTargetGetSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSnapshotsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves search metrics data. The data provides a snapshot of how your users interact with your search application and how effective the application is.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_snapshots(
    XAmzTargetGetSnapshots.AWS_KENDRA_FRONTEND_SERVICE_GET_SNAPSHOTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSnapshotsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_snapshots(
    XAmzTargetGetSnapshots.AWS_KENDRA_FRONTEND_SERVICE_GET_SNAPSHOTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSnapshotsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSnapshotsOrStr](amazon_kendra/models/enums/x_amz_target_get_snapshots.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [GetSnapshotsErrorBody](amazon_kendra/errors/get_snapshots_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSnapshotsErrorBody](amazon_kendra/errors/get_snapshots_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_entity_personas(x_amz_target: XAmzTargetListEntityPersonasOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEntityPersonasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists specific permissions of users and groups with access to your Amazon Kendra experience.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_entity_personas(
    XAmzTargetListEntityPersonas.AWS_KENDRA_FRONTEND_SERVICE_LIST_ENTITY_PERSONAS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEntityPersonasErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_entity_personas(
    XAmzTargetListEntityPersonas.AWS_KENDRA_FRONTEND_SERVICE_LIST_ENTITY_PERSONAS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEntityPersonasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEntityPersonasOrStr](amazon_kendra/models/enums/x_amz_target_list_entity_personas.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ListEntityPersonasErrorBody](amazon_kendra/errors/list_entity_personas_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEntityPersonasErrorBody](amazon_kendra/errors/list_entity_personas_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_experience_entities(x_amz_target: XAmzTargetListExperienceEntitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListExperienceEntitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists users or groups in your IAM Identity Center identity source that are granted access to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information on creating a search application experience, see Building a search experience with no code.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_experience_entities(
    XAmzTargetListExperienceEntities.AWS_KENDRA_FRONTEND_SERVICE_LIST_EXPERIENCE_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExperienceEntitiesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_experience_entities(
    XAmzTargetListExperienceEntities.AWS_KENDRA_FRONTEND_SERVICE_LIST_EXPERIENCE_ENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExperienceEntitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListExperienceEntitiesOrStr](amazon_kendra/models/enums/x_amz_target_list_experience_entities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ListExperienceEntitiesErrorBody](amazon_kendra/errors/list_experience_entities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListExperienceEntitiesErrorBody](amazon_kendra/errors/list_experience_entities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_groups_older_than_ordering_id(x_amz_target: XAmzTargetListGroupsOlderThanOrderingIdOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListGroupsOlderThanOrderingIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides a list of groups that are mapped to users before a given ordering or timestamp identifier. ListGroupsOlderThanOrderingId is currently not supported in the Amazon Web Services GovCloud (US-West) region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_groups_older_than_ordering_id(
    XAmzTargetListGroupsOlderThanOrderingId.AWS_KENDRA_FRONTEND_SERVICE_LIST_GROUPS_OLDER_THAN_ORDERING_ID
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupsOlderThanOrderingIdErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_groups_older_than_ordering_id(
    XAmzTargetListGroupsOlderThanOrderingId.AWS_KENDRA_FRONTEND_SERVICE_LIST_GROUPS_OLDER_THAN_ORDERING_ID
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupsOlderThanOrderingIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListGroupsOlderThanOrderingIdOrStr](amazon_kendra/models/enums/x_amz_target_list_groups_older_than_ordering_id.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ListGroupsOlderThanOrderingIdErrorBody](amazon_kendra/errors/list_groups_older_than_ordering_id_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListGroupsOlderThanOrderingIdErrorBody](amazon_kendra/errors/list_groups_older_than_ordering_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_indices(x_amz_target: XAmzTargetListIndicesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListIndicesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the Amazon Kendra indexes that you created.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_indices(
    XAmzTargetListIndices.AWS_KENDRA_FRONTEND_SERVICE_LIST_INDICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIndicesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_indices(
    XAmzTargetListIndices.AWS_KENDRA_FRONTEND_SERVICE_LIST_INDICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIndicesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListIndicesOrStr](amazon_kendra/models/enums/x_amz_target_list_indices.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ListIndicesErrorBody](amazon_kendra/errors/list_indices_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListIndicesErrorBody](amazon_kendra/errors/list_indices_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of tags associated with a resource. Indexes, FAQs, data sources, and other resources can have tags associated with them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AWS_KENDRA_FRONTEND_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AWS_KENDRA_FRONTEND_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_kendra/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_kendra/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_kendra/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_thesauri(x_amz_target: XAmzTargetListThesauriOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListThesauriErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the thesauri for an index.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_thesauri(
    XAmzTargetListThesauri.AWS_KENDRA_FRONTEND_SERVICE_LIST_THESAURI
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThesauriErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_thesauri(
    XAmzTargetListThesauri.AWS_KENDRA_FRONTEND_SERVICE_LIST_THESAURI
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThesauriErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListThesauriOrStr](amazon_kendra/models/enums/x_amz_target_list_thesauri.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ListThesauriErrorBody](amazon_kendra/errors/list_thesauri_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListThesauriErrorBody](amazon_kendra/errors/list_thesauri_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def query(x_amz_target: XAmzTargetQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, QueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Searches an index given an input query. If you are working with large language models (LLMs) or implementing retrieval augmented generation (RAG) systems, you can use Amazon Kendra's Retrieve API, which can return longer semantically relevant passages. We recommend using the Retrieve API instead of filing a service limit increase to increase the Query API document excerpt length. You can configure boosting or relevance tuning at the query level to override boosting at the index level, filter based on document fields/attributes and faceted search, and filter based on the user or their group access to documents. You can also include certain fields in the response that might provide useful additional information. A query response contains three types of results. Relevant suggested answers. The answers can be either a text excerpt or table excerpt. The answer can be highlighted in the excerpt. Matching FAQs or questions-answer from your FAQ file. Relevant documents. This result type includes an excerpt of the document with the document title. The searched terms can be highlighted in the excerpt. You can specify that the query return only one type of result using the QueryResultTypeFilt

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.query(XAmzTargetQuery.AWS_KENDRA_FRONTEND_SERVICE_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type QueryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.query(XAmzTargetQuery.AWS_KENDRA_FRONTEND_SERVICE_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type QueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetQueryOrStr](amazon_kendra/models/enums/x_amz_target_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [QueryErrorBody](amazon_kendra/errors/query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[QueryErrorBody](amazon_kendra/errors/query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def rescore(x_amz_target: XAmzTargetRescoreOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RescoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Rescores or re-ranks search results from a search service such as OpenSearch (self managed). You use the semantic search capabilities of Amazon Kendra Intelligent Ranking to improve the search service's results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.rescore(XAmzTargetRescore.AWS_KENDRA_RERANKING_FRONTEND_SERVICE_RESCORE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RescoreErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.rescore(
    XAmzTargetRescore.AWS_KENDRA_RERANKING_FRONTEND_SERVICE_RESCORE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RescoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRescoreOrStr](amazon_kendra/models/enums/x_amz_target_rescore.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [RescoreErrorBody](amazon_kendra/errors/rescore_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RescoreErrorBody](amazon_kendra/errors/rescore_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve(x_amz_target: XAmzTargetRetrieveOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RetrieveErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves relevant passages or text excerpts given an input query. This API is similar to the Query API. However, by default, the Query API only returns excerpt passages of up to 100 token words. With the Retrieve API, you can retrieve longer passages of up to 200 token words and up to 100 semantically relevant passages. This doesn't include question-answer or FAQ type responses from your index. The passages are text excerpts that can be semantically extracted from multiple documents and multiple parts of the same document. If in extreme cases your documents produce zero passages using the Retrieve API, you can alternatively use the Query API and its types of responses. You can also do the following: Override boosting at the index level Filter based on document fields or attributes Filter based on the user or their group access to documents View the confidence score bucket for a retrieved passage result. The confidence bucket provides a relative ranking that indicates how confident Amazon Kendra is that the response is relevant to the query. Confidence score buckets are currently available only for English. You can also include certain fields in the response that might provide usef

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.retrieve(XAmzTargetRetrieve.AWS_KENDRA_FRONTEND_SERVICE_RETRIEVE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RetrieveErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.retrieve(
    XAmzTargetRetrieve.AWS_KENDRA_FRONTEND_SERVICE_RETRIEVE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RetrieveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRetrieveOrStr](amazon_kendra/models/enums/x_amz_target_retrieve.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [RetrieveErrorBody](amazon_kendra/errors/retrieve_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RetrieveErrorBody](amazon_kendra/errors/retrieve_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def submit_feedback(x_amz_target: XAmzTargetSubmitFeedbackOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SubmitFeedbackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables you to provide feedback to Amazon Kendra to improve the performance of your index. SubmitFeedback is currently not supported in the Amazon Web Services GovCloud (US-West) region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.submit_feedback(
    XAmzTargetSubmitFeedback.AWS_KENDRA_FRONTEND_SERVICE_SUBMIT_FEEDBACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitFeedbackErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.submit_feedback(
    XAmzTargetSubmitFeedback.AWS_KENDRA_FRONTEND_SERVICE_SUBMIT_FEEDBACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitFeedbackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSubmitFeedbackOrStr](amazon_kendra/models/enums/x_amz_target_submit_feedback.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [SubmitFeedbackErrorBody](amazon_kendra/errors/submit_feedback_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SubmitFeedbackErrorBody](amazon_kendra/errors/submit_feedback_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the specified tag to the specified index, FAQ, data source, or other resource. If the tag already exists, the existing value is replaced with the new value.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource(
    XAmzTargetTagResource.AWS_KENDRA_FRONTEND_SERVICE_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource(
    XAmzTargetTagResource.AWS_KENDRA_FRONTEND_SERVICE_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_kendra/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [TagResourceErrorBody](amazon_kendra/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_kendra/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a tag from an index, FAQ, data source, or other resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.AWS_KENDRA_FRONTEND_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.AWS_KENDRA_FRONTEND_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_kendra/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_kendra/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_kendra/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_query_suggestions_config(x_amz_target: XAmzTargetUpdateQuerySuggestionsConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateQuerySuggestionsConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the settings of query suggestions for an index. Amazon Kendra supports partial updates, so you only need to provide the fields you want to update. If an update is currently processing, you need to wait for the update to finish before making another update. Updates to query suggestions settings might not take effect right away. The time for your updated settings to take effect depends on the updates made and the number of search queries in your index. You can still enable/disable query suggestions at any time. UpdateQuerySuggestionsConfig is currently not supported in the Amazon Web Services GovCloud (US-West) region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_query_suggestions_config(
    XAmzTargetUpdateQuerySuggestionsConfig.AWS_KENDRA_FRONTEND_SERVICE_UPDATE_QUERY_SUGGESTIONS_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateQuerySuggestionsConfigErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_query_suggestions_config(
    XAmzTargetUpdateQuerySuggestionsConfig.AWS_KENDRA_FRONTEND_SERVICE_UPDATE_QUERY_SUGGESTIONS_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateQuerySuggestionsConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateQuerySuggestionsConfigOrStr](amazon_kendra/models/enums/x_amz_target_update_query_suggestions_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [UpdateQuerySuggestionsConfigErrorBody](amazon_kendra/errors/update_query_suggestions_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateQuerySuggestionsConfigErrorBody](amazon_kendra/errors/update_query_suggestions_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PrincipalMapping

> Source: [PrincipalMapping](amazon_kendra/apis/principal_mapping.py)

<details>
<summary><code>def delete_principal_mapping(x_amz_target: XAmzTargetAwsKendraFrontendServicePrincipalMappingApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeletePrincipalMappingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a group so that all users that belong to the group can no longer access documents only available to that group. For example, after deleting the group "Summer Interns", all interns who belonged to that group no longer see intern-only documents in their search results. If you want to delete or replace users or sub groups of a group, you need to use the PutPrincipalMapping operation. For example, if a user in the group "Engineering" leaves the engineering team and another user takes their place, you provide an updated list of users or sub groups that belong to the "Engineering" group when calling PutPrincipalMapping. You can update your internal list of users or sub groups and input this list when calling PutPrincipalMapping. DeletePrincipalMapping is currently not supported in the Amazon Web Services GovCloud (US-West) region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.principal_mapping.with_raw_response.delete_principal_mapping(
    XAmzTargetAwsKendraFrontendServicePrincipalMappingApi.AWS_KENDRA_FRONTEND_SERVICE_DELETE_PRINCIPAL_MAPPING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePrincipalMappingErrorBody
```

**Async**

```python
result = await async_client.principal_mapping.with_raw_response.delete_principal_mapping(
    XAmzTargetAwsKendraFrontendServicePrincipalMappingApi.AWS_KENDRA_FRONTEND_SERVICE_DELETE_PRINCIPAL_MAPPING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePrincipalMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKendraFrontendServicePrincipalMappingApiOrStr](amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_principal_mapping_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DeletePrincipalMappingErrorBody](amazon_kendra/errors/delete_principal_mapping_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeletePrincipalMappingErrorBody](amazon_kendra/errors/delete_principal_mapping_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_principal_mapping(x_amz_target: XAmzTargetDescribePrincipalMappingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribePrincipalMappingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the processing of PUT and DELETE actions for mapping users to their groups. This includes information on the status of actions currently processing or yet to be processed, when actions were last updated, when actions were received by Amazon Kendra, the latest action that should process and apply after other actions, and useful error messages if an action could not be processed. DescribePrincipalMapping is currently not supported in the Amazon Web Services GovCloud (US-West) region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.principal_mapping.with_raw_response.describe_principal_mapping(
    XAmzTargetDescribePrincipalMapping.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_PRINCIPAL_MAPPING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePrincipalMappingErrorBody
```

**Async**

```python
result = await async_client.principal_mapping.with_raw_response.describe_principal_mapping(
    XAmzTargetDescribePrincipalMapping.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_PRINCIPAL_MAPPING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePrincipalMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribePrincipalMappingOrStr](amazon_kendra/models/enums/x_amz_target_describe_principal_mapping.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DescribePrincipalMappingErrorBody](amazon_kendra/errors/describe_principal_mapping_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribePrincipalMappingErrorBody](amazon_kendra/errors/describe_principal_mapping_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_principal_mapping(x_amz_target: XAmzTargetPutPrincipalMappingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutPrincipalMappingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Maps users to their groups so that you only need to provide the user ID when you issue the query. You can also map sub groups to groups. For example, the group "Company Intellectual Property Teams" includes sub groups "Research" and "Engineering". These sub groups include their own list of users or people who work in these teams. Only users who work in research and engineering, and therefore belong in the intellectual property group, can see top-secret company documents in their search results. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents. For more information, see Filtering on user context. If more than five PUT actions for a group are currently processing, a validation exception is thrown.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.principal_mapping.with_raw_response.put_principal_mapping(
    XAmzTargetPutPrincipalMapping.AWS_KENDRA_FRONTEND_SERVICE_PUT_PRINCIPAL_MAPPING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPrincipalMappingErrorBody
```

**Async**

```python
result = await async_client.principal_mapping.with_raw_response.put_principal_mapping(
    XAmzTargetPutPrincipalMapping.AWS_KENDRA_FRONTEND_SERVICE_PUT_PRINCIPAL_MAPPING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutPrincipalMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutPrincipalMappingOrStr](amazon_kendra/models/enums/x_amz_target_put_principal_mapping.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [PutPrincipalMappingErrorBody](amazon_kendra/errors/put_principal_mapping_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutPrincipalMappingErrorBody](amazon_kendra/errors/put_principal_mapping_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Queries

> Source: [Queries](amazon_kendra/apis/queries.py)

<details>
<summary><code>def query2(x_amz_target: XAmzTargetQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, Query2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Searches an index given an input query. If you are working with large language models (LLMs) or implementing retrieval augmented generation (RAG) systems, you can use Amazon Kendra's Retrieve API, which can return longer semantically relevant passages. We recommend using the Retrieve API instead of filing a service limit increase to increase the Query API document excerpt length. You can configure boosting or relevance tuning at the query level to override boosting at the index level, filter based on document fields/attributes and faceted search, and filter based on the user or their group access to documents. You can also include certain fields in the response that might provide useful additional information. A query response contains three types of results. Relevant suggested answers. The answers can be either a text excerpt or table excerpt. The answer can be highlighted in the excerpt. Matching FAQs or questions-answer from your FAQ file. Relevant documents. This result type includes an excerpt of the document with the document title. The searched terms can be highlighted in the excerpt. You can specify that the query return only one type of result using the QueryResultTypeFilt

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.queries.with_raw_response.query2(XAmzTargetQuery.AWS_KENDRA_FRONTEND_SERVICE_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Query2ErrorBody
```

**Async**

```python
result = await async_client.queries.with_raw_response.query2(XAmzTargetQuery.AWS_KENDRA_FRONTEND_SERVICE_QUERY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Query2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetQueryOrStr](amazon_kendra/models/enums/x_amz_target_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [Query2ErrorBody](amazon_kendra/errors/query2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[Query2ErrorBody](amazon_kendra/errors/query2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve2(x_amz_target: XAmzTargetRetrieveOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, Retrieve2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves relevant passages or text excerpts given an input query. This API is similar to the Query API. However, by default, the Query API only returns excerpt passages of up to 100 token words. With the Retrieve API, you can retrieve longer passages of up to 200 token words and up to 100 semantically relevant passages. This doesn't include question-answer or FAQ type responses from your index. The passages are text excerpts that can be semantically extracted from multiple documents and multiple parts of the same document. If in extreme cases your documents produce zero passages using the Retrieve API, you can alternatively use the Query API and its types of responses. You can also do the following: Override boosting at the index level Filter based on document fields or attributes Filter based on the user or their group access to documents View the confidence score bucket for a retrieved passage result. The confidence bucket provides a relative ranking that indicates how confident Amazon Kendra is that the response is relevant to the query. Confidence score buckets are currently available only for English. You can also include certain fields in the response that might provide usef

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.queries.with_raw_response.retrieve2(XAmzTargetRetrieve.AWS_KENDRA_FRONTEND_SERVICE_RETRIEVE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Retrieve2ErrorBody
```

**Async**

```python
result = await async_client.queries.with_raw_response.retrieve2(XAmzTargetRetrieve.AWS_KENDRA_FRONTEND_SERVICE_RETRIEVE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type Retrieve2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRetrieveOrStr](amazon_kendra/models/enums/x_amz_target_retrieve.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [Retrieve2ErrorBody](amazon_kendra/errors/retrieve2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[Retrieve2ErrorBody](amazon_kendra/errors/retrieve2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## QuerySuggestions

> Source: [QuerySuggestions](amazon_kendra/apis/query_suggestions.py)

<details>
<summary><code>def get_query_suggestions(x_amz_target: XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetQuerySuggestionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetches the queries that are suggested to your users. GetQuerySuggestions is currently not supported in the Amazon Web Services GovCloud (US-West) region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_suggestions.with_raw_response.get_query_suggestions(
    XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApi.AWS_KENDRA_FRONTEND_SERVICE_GET_QUERY_SUGGESTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQuerySuggestionsErrorBody
```

**Async**

```python
result = await async_client.query_suggestions.with_raw_response.get_query_suggestions(
    XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApi.AWS_KENDRA_FRONTEND_SERVICE_GET_QUERY_SUGGESTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetQuerySuggestionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApiOrStr](amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_query_suggestions_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [GetQuerySuggestionsErrorBody](amazon_kendra/errors/get_query_suggestions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetQuerySuggestionsErrorBody](amazon_kendra/errors/get_query_suggestions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## QuerySuggestionsBlockList

> Source: [QuerySuggestionsBlockList](amazon_kendra/apis/query_suggestions_block_list.py)

<details>
<summary><code>def create_query_suggestions_block_list(x_amz_target: XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateQuerySuggestionsBlockListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a block list to exlcude certain queries from suggestions. Any query that contains words or phrases specified in the block list is blocked or filtered out from being shown as a suggestion. You need to provide the file location of your block list text file in your S3 bucket. In your text file, enter each block word or phrase on a separate line. For information on the current quota limits for block lists, see Quotas for Amazon Kendra. CreateQuerySuggestionsBlockList is currently not supported in the Amazon Web Services GovCloud (US-West) region. For an example of creating a block list for query suggestions using the Python SDK, see Query suggestions block list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_suggestions_block_list.with_raw_response.create_query_suggestions_block_list(
    XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApi.AWS_KENDRA_FRONTEND_SERVICE_CREATE_QUERY_SUGGESTIONS_BLOCK_LIST,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateQuerySuggestionsBlockListErrorBody
```

**Async**

```python
result = await async_client.query_suggestions_block_list.with_raw_response.create_query_suggestions_block_list(
    XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApi.AWS_KENDRA_FRONTEND_SERVICE_CREATE_QUERY_SUGGESTIONS_BLOCK_LIST,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateQuerySuggestionsBlockListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApiOrStr](amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_query_suggestions_block_list_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [CreateQuerySuggestionsBlockListErrorBody](amazon_kendra/errors/create_query_suggestions_block_list_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateQuerySuggestionsBlockListErrorBody](amazon_kendra/errors/create_query_suggestions_block_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_query_suggestions_block_list(x_amz_target: XAmzTargetDeleteQuerySuggestionsBlockListOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteQuerySuggestionsBlockListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a block list used for query suggestions for an index. A deleted block list might not take effect right away. Amazon Kendra needs to refresh the entire suggestions list to add back the queries that were previously blocked. DeleteQuerySuggestionsBlockList is currently not supported in the Amazon Web Services GovCloud (US-West) region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_suggestions_block_list.with_raw_response.delete_query_suggestions_block_list(
    XAmzTargetDeleteQuerySuggestionsBlockList.AWS_KENDRA_FRONTEND_SERVICE_DELETE_QUERY_SUGGESTIONS_BLOCK_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteQuerySuggestionsBlockListErrorBody
```

**Async**

```python
result = await async_client.query_suggestions_block_list.with_raw_response.delete_query_suggestions_block_list(
    XAmzTargetDeleteQuerySuggestionsBlockList.AWS_KENDRA_FRONTEND_SERVICE_DELETE_QUERY_SUGGESTIONS_BLOCK_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteQuerySuggestionsBlockListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteQuerySuggestionsBlockListOrStr](amazon_kendra/models/enums/x_amz_target_delete_query_suggestions_block_list.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DeleteQuerySuggestionsBlockListErrorBody](amazon_kendra/errors/delete_query_suggestions_block_list_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteQuerySuggestionsBlockListErrorBody](amazon_kendra/errors/delete_query_suggestions_block_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_query_suggestions_block_list(x_amz_target: XAmzTargetDescribeQuerySuggestionsBlockListOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeQuerySuggestionsBlockListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a block list used for query suggestions for an index. This is used to check the current settings that are applied to a block list. DescribeQuerySuggestionsBlockList is currently not supported in the Amazon Web Services GovCloud (US-West) region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_suggestions_block_list.with_raw_response.describe_query_suggestions_block_list(
    XAmzTargetDescribeQuerySuggestionsBlockList.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_QUERY_SUGGESTIONS_BLOCK_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeQuerySuggestionsBlockListErrorBody
```

**Async**

```python
result = await async_client.query_suggestions_block_list.with_raw_response.describe_query_suggestions_block_list(
    XAmzTargetDescribeQuerySuggestionsBlockList.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_QUERY_SUGGESTIONS_BLOCK_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeQuerySuggestionsBlockListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeQuerySuggestionsBlockListOrStr](amazon_kendra/models/enums/x_amz_target_describe_query_suggestions_block_list.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DescribeQuerySuggestionsBlockListErrorBody](amazon_kendra/errors/describe_query_suggestions_block_list_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeQuerySuggestionsBlockListErrorBody](amazon_kendra/errors/describe_query_suggestions_block_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_query_suggestions_block_lists(x_amz_target: XAmzTargetListQuerySuggestionsBlockListsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListQuerySuggestionsBlockListsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the block lists used for query suggestions for an index. For information on the current quota limits for block lists, see Quotas for Amazon Kendra. ListQuerySuggestionsBlockLists is currently not supported in the Amazon Web Services GovCloud (US-West) region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_suggestions_block_list.with_raw_response.list_query_suggestions_block_lists(
    XAmzTargetListQuerySuggestionsBlockLists.AWS_KENDRA_FRONTEND_SERVICE_LIST_QUERY_SUGGESTIONS_BLOCK_LISTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListQuerySuggestionsBlockListsErrorBody
```

**Async**

```python
result = await async_client.query_suggestions_block_list.with_raw_response.list_query_suggestions_block_lists(
    XAmzTargetListQuerySuggestionsBlockLists.AWS_KENDRA_FRONTEND_SERVICE_LIST_QUERY_SUGGESTIONS_BLOCK_LISTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListQuerySuggestionsBlockListsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListQuerySuggestionsBlockListsOrStr](amazon_kendra/models/enums/x_amz_target_list_query_suggestions_block_lists.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ListQuerySuggestionsBlockListsErrorBody](amazon_kendra/errors/list_query_suggestions_block_lists_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListQuerySuggestionsBlockListsErrorBody](amazon_kendra/errors/list_query_suggestions_block_lists_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_query_suggestions_block_list(x_amz_target: XAmzTargetUpdateQuerySuggestionsBlockListOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateQuerySuggestionsBlockListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a block list used for query suggestions for an index. Updates to a block list might not take effect right away. Amazon Kendra needs to refresh the entire suggestions list to apply any updates to the block list. Other changes not related to the block list apply immediately. If a block list is updating, then you need to wait for the first update to finish before submitting another update. Amazon Kendra supports partial updates, so you only need to provide the fields you want to update. UpdateQuerySuggestionsBlockList is currently not supported in the Amazon Web Services GovCloud (US-West) region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.query_suggestions_block_list.with_raw_response.update_query_suggestions_block_list(
    XAmzTargetUpdateQuerySuggestionsBlockList.AWS_KENDRA_FRONTEND_SERVICE_UPDATE_QUERY_SUGGESTIONS_BLOCK_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateQuerySuggestionsBlockListErrorBody
```

**Async**

```python
result = await async_client.query_suggestions_block_list.with_raw_response.update_query_suggestions_block_list(
    XAmzTargetUpdateQuerySuggestionsBlockList.AWS_KENDRA_FRONTEND_SERVICE_UPDATE_QUERY_SUGGESTIONS_BLOCK_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateQuerySuggestionsBlockListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateQuerySuggestionsBlockListOrStr](amazon_kendra/models/enums/x_amz_target_update_query_suggestions_block_list.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [UpdateQuerySuggestionsBlockListErrorBody](amazon_kendra/errors/update_query_suggestions_block_list_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateQuerySuggestionsBlockListErrorBody](amazon_kendra/errors/update_query_suggestions_block_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RescoreExecutionPlan

> Source: [RescoreExecutionPlan](amazon_kendra/apis/rescore_execution_plan.py)

<details>
<summary><code>def create_rescore_execution_plan(x_amz_target: XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateRescoreExecutionPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource used for provisioning the Rescore API. You set the number of capacity units that you require for Amazon Kendra Intelligent Ranking to rescore or re-rank a search service's results. For an example of using the CreateRescoreExecutionPlan API, including using the Python and Java SDKs, see Semantically ranking a search service's results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rescore_execution_plan.with_raw_response.create_rescore_execution_plan(
    XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApi.AWS_KENDRA_RERANKING_FRONTEND_SERVICE_CREATE_RESCORE_EXECUTION_PLAN,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRescoreExecutionPlanErrorBody
```

**Async**

```python
result = await async_client.rescore_execution_plan.with_raw_response.create_rescore_execution_plan(
    XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApi.AWS_KENDRA_RERANKING_FRONTEND_SERVICE_CREATE_RESCORE_EXECUTION_PLAN,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRescoreExecutionPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApiOrStr](amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_rescore_execution_plan_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [CreateRescoreExecutionPlanErrorBody](amazon_kendra/errors/create_rescore_execution_plan_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateRescoreExecutionPlanErrorBody](amazon_kendra/errors/create_rescore_execution_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_rescore_execution_plan(x_amz_target: XAmzTargetDeleteRescoreExecutionPlanOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRescoreExecutionPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource used for provisioning the Rescore API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rescore_execution_plan.with_raw_response.delete_rescore_execution_plan(
    XAmzTargetDeleteRescoreExecutionPlan.AWS_KENDRA_RERANKING_FRONTEND_SERVICE_DELETE_RESCORE_EXECUTION_PLAN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRescoreExecutionPlanErrorBody
```

**Async**

```python
result = await async_client.rescore_execution_plan.with_raw_response.delete_rescore_execution_plan(
    XAmzTargetDeleteRescoreExecutionPlan.AWS_KENDRA_RERANKING_FRONTEND_SERVICE_DELETE_RESCORE_EXECUTION_PLAN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRescoreExecutionPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteRescoreExecutionPlanOrStr](amazon_kendra/models/enums/x_amz_target_delete_rescore_execution_plan.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DeleteRescoreExecutionPlanErrorBody](amazon_kendra/errors/delete_rescore_execution_plan_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRescoreExecutionPlanErrorBody](amazon_kendra/errors/delete_rescore_execution_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_rescore_execution_plan(x_amz_target: XAmzTargetDescribeRescoreExecutionPlanOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRescoreExecutionPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource used for provisioning the Rescore API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rescore_execution_plan.with_raw_response.describe_rescore_execution_plan(
    XAmzTargetDescribeRescoreExecutionPlan.AWS_KENDRA_RERANKING_FRONTEND_SERVICE_DESCRIBE_RESCORE_EXECUTION_PLAN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRescoreExecutionPlanErrorBody
```

**Async**

```python
result = await async_client.rescore_execution_plan.with_raw_response.describe_rescore_execution_plan(
    XAmzTargetDescribeRescoreExecutionPlan.AWS_KENDRA_RERANKING_FRONTEND_SERVICE_DESCRIBE_RESCORE_EXECUTION_PLAN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRescoreExecutionPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRescoreExecutionPlanOrStr](amazon_kendra/models/enums/x_amz_target_describe_rescore_execution_plan.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DescribeRescoreExecutionPlanErrorBody](amazon_kendra/errors/describe_rescore_execution_plan_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRescoreExecutionPlanErrorBody](amazon_kendra/errors/describe_rescore_execution_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_rescore_execution_plans(x_amz_target: XAmzTargetListRescoreExecutionPlansOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListRescoreExecutionPlansErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists your rescore execution plans. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource used for provisioning the Rescore API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rescore_execution_plan.with_raw_response.list_rescore_execution_plans(
    XAmzTargetListRescoreExecutionPlans.AWS_KENDRA_RERANKING_FRONTEND_SERVICE_LIST_RESCORE_EXECUTION_PLANS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRescoreExecutionPlansErrorBody
```

**Async**

```python
result = await async_client.rescore_execution_plan.with_raw_response.list_rescore_execution_plans(
    XAmzTargetListRescoreExecutionPlans.AWS_KENDRA_RERANKING_FRONTEND_SERVICE_LIST_RESCORE_EXECUTION_PLANS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRescoreExecutionPlansErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRescoreExecutionPlansOrStr](amazon_kendra/models/enums/x_amz_target_list_rescore_execution_plans.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ListRescoreExecutionPlansErrorBody](amazon_kendra/errors/list_rescore_execution_plans_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListRescoreExecutionPlansErrorBody](amazon_kendra/errors/list_rescore_execution_plans_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_rescore_execution_plan(x_amz_target: XAmzTargetUpdateRescoreExecutionPlanOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateRescoreExecutionPlanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource used for provisioning the Rescore API. You can update the number of capacity units you require for Amazon Kendra Intelligent Ranking to rescore or re-rank a search service's results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rescore_execution_plan.with_raw_response.update_rescore_execution_plan(
    XAmzTargetUpdateRescoreExecutionPlan.AWS_KENDRA_RERANKING_FRONTEND_SERVICE_UPDATE_RESCORE_EXECUTION_PLAN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRescoreExecutionPlanErrorBody
```

**Async**

```python
result = await async_client.rescore_execution_plan.with_raw_response.update_rescore_execution_plan(
    XAmzTargetUpdateRescoreExecutionPlan.AWS_KENDRA_RERANKING_FRONTEND_SERVICE_UPDATE_RESCORE_EXECUTION_PLAN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRescoreExecutionPlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateRescoreExecutionPlanOrStr](amazon_kendra/models/enums/x_amz_target_update_rescore_execution_plan.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [UpdateRescoreExecutionPlanErrorBody](amazon_kendra/errors/update_rescore_execution_plan_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateRescoreExecutionPlanErrorBody](amazon_kendra/errors/update_rescore_execution_plan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Thesaurus

> Source: [Thesaurus](amazon_kendra/apis/thesaurus.py)

<details>
<summary><code>def create_thesaurus(x_amz_target: XAmzTargetAwsKendraFrontendServiceThesaurusApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateThesaurusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a thesaurus for an index. The thesaurus contains a list of synonyms in Solr format. For an example of adding a thesaurus file to an index, see Adding custom synonyms to an index.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thesaurus.with_raw_response.create_thesaurus(
    XAmzTargetAwsKendraFrontendServiceThesaurusApi.AWS_KENDRA_FRONTEND_SERVICE_CREATE_THESAURUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateThesaurusErrorBody
```

**Async**

```python
result = await async_client.thesaurus.with_raw_response.create_thesaurus(
    XAmzTargetAwsKendraFrontendServiceThesaurusApi.AWS_KENDRA_FRONTEND_SERVICE_CREATE_THESAURUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateThesaurusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsKendraFrontendServiceThesaurusApiOrStr](amazon_kendra/models/enums/x_amz_target_aws_kendra_frontend_service_thesaurus_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [CreateThesaurusErrorBody](amazon_kendra/errors/create_thesaurus_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateThesaurusErrorBody](amazon_kendra/errors/create_thesaurus_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_thesaurus(x_amz_target: XAmzTargetDeleteThesaurusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteThesaurusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Amazon Kendra thesaurus.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thesaurus.with_raw_response.delete_thesaurus(
    XAmzTargetDeleteThesaurus.AWS_KENDRA_FRONTEND_SERVICE_DELETE_THESAURUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteThesaurusErrorBody
```

**Async**

```python
result = await async_client.thesaurus.with_raw_response.delete_thesaurus(
    XAmzTargetDeleteThesaurus.AWS_KENDRA_FRONTEND_SERVICE_DELETE_THESAURUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteThesaurusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteThesaurusOrStr](amazon_kendra/models/enums/x_amz_target_delete_thesaurus.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DeleteThesaurusErrorBody](amazon_kendra/errors/delete_thesaurus_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteThesaurusErrorBody](amazon_kendra/errors/delete_thesaurus_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_thesaurus(x_amz_target: XAmzTargetDescribeThesaurusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeThesaurusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about an Amazon Kendra thesaurus.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thesaurus.with_raw_response.describe_thesaurus(
    XAmzTargetDescribeThesaurus.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_THESAURUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeThesaurusErrorBody
```

**Async**

```python
result = await async_client.thesaurus.with_raw_response.describe_thesaurus(
    XAmzTargetDescribeThesaurus.AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_THESAURUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeThesaurusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeThesaurusOrStr](amazon_kendra/models/enums/x_amz_target_describe_thesaurus.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [DescribeThesaurusErrorBody](amazon_kendra/errors/describe_thesaurus_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeThesaurusErrorBody](amazon_kendra/errors/describe_thesaurus_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_thesauri2(x_amz_target: XAmzTargetListThesauriOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListThesauri2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the thesauri for an index.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thesaurus.with_raw_response.list_thesauri2(
    XAmzTargetListThesauri.AWS_KENDRA_FRONTEND_SERVICE_LIST_THESAURI
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThesauri2ErrorBody
```

**Async**

```python
result = await async_client.thesaurus.with_raw_response.list_thesauri2(
    XAmzTargetListThesauri.AWS_KENDRA_FRONTEND_SERVICE_LIST_THESAURI
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListThesauri2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListThesauriOrStr](amazon_kendra/models/enums/x_amz_target_list_thesauri.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [ListThesauri2ErrorBody](amazon_kendra/errors/list_thesauri2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListThesauri2ErrorBody](amazon_kendra/errors/list_thesauri2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_thesaurus(x_amz_target: XAmzTargetUpdateThesaurusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateThesaurusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a thesaurus for an index.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.thesaurus.with_raw_response.update_thesaurus(
    XAmzTargetUpdateThesaurus.AWS_KENDRA_FRONTEND_SERVICE_UPDATE_THESAURUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThesaurusErrorBody
```

**Async**

```python
result = await async_client.thesaurus.with_raw_response.update_thesaurus(
    XAmzTargetUpdateThesaurus.AWS_KENDRA_FRONTEND_SERVICE_UPDATE_THESAURUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThesaurusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateThesaurusOrStr](amazon_kendra/models/enums/x_amz_target_update_thesaurus.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_kendra/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_kendra/core/results.py)&#91;None, [UpdateThesaurusErrorBody](amazon_kendra/errors/update_thesaurus_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateThesaurusErrorBody](amazon_kendra/errors/update_thesaurus_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_kendra/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_kendra/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

