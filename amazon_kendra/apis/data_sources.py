from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_data_source_error import CreateDataSourceErrorBody, create_data_source_error_mapper
from ..errors.delete_data_source_error import DeleteDataSourceErrorBody, delete_data_source_error_mapper
from ..errors.describe_data_source_error import DescribeDataSourceErrorBody, describe_data_source_error_mapper
from ..errors.list_data_source_sync_jobs2_error import (
    ListDataSourceSyncJobs2ErrorBody,
    list_data_source_sync_jobs2_error_mapper,
)
from ..errors.list_data_sources_error import ListDataSourcesErrorBody, list_data_sources_error_mapper
from ..errors.start_data_source_sync_job2_error import (
    StartDataSourceSyncJob2ErrorBody,
    start_data_source_sync_job2_error_mapper,
)
from ..errors.update_data_source_error import UpdateDataSourceErrorBody, update_data_source_error_mapper
from ..models.enums.x_amz_target_aws_kendra_frontend_service_data_sources_api import (
    XAmzTargetAwsKendraFrontendServiceDataSourcesApiOrStr,
)
from ..models.enums.x_amz_target_delete_data_source import XAmzTargetDeleteDataSourceOrStr
from ..models.enums.x_amz_target_describe_data_source import XAmzTargetDescribeDataSourceOrStr
from ..models.enums.x_amz_target_list_data_source_sync_jobs import XAmzTargetListDataSourceSyncJobsOrStr
from ..models.enums.x_amz_target_list_data_sources import XAmzTargetListDataSourcesOrStr
from ..models.enums.x_amz_target_start_data_source_sync_job import XAmzTargetStartDataSourceSyncJobOrStr
from ..models.enums.x_amz_target_update_data_source import XAmzTargetUpdateDataSourceOrStr
from ..server.server import Server


class DataSources:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataSourcesWithRawResponse(client, server, auth)

    def create_data_source(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceDataSourcesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a data source connector that you want to use with an Amazon Kendra index. You specify a name, data
        source connector type and description for your data source. You also specify configuration information for the
        data source connector. CreateDataSource is a synchronous operation. The operation returns 200 if the data source
        was successfully created. Otherwise, an exception is raised. For an example of creating an index and data source
        using the Python SDK, see Getting started with Python SDK. For an example of creating an index and data source
        using the Java SDK, see Getting started with Java SDK.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceAlreadyExistException;
                ValidationException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_data_source(x_amz_target, request_options=request_options))

    def delete_data_source(
        self, x_amz_target: XAmzTargetDeleteDataSourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an Amazon Kendra data source connector. An exception is not thrown if the data source is already
        being deleted. While the data source is being deleted, the Status field returned by a call to the
        DescribeDataSource API is set to DELETING. For more information, see Deleting Data Sources. Deleting an entire
        data source or re-syncing your index after deleting specific documents from a data source could take up to an
        hour or more, depending on the number of documents you want to delete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_data_source(x_amz_target, request_options=request_options))

    def describe_data_source(
        self, x_amz_target: XAmzTargetDescribeDataSourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about an Amazon Kendra data source connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_data_source(x_amz_target, request_options=request_options))

    def list_data_source_sync_jobs2(
        self,
        x_amz_target: XAmzTargetListDataSourceSyncJobsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets statistics about synchronizing a data source connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_data_source_sync_jobs2(x_amz_target, request_options=request_options)
        )

    def list_data_sources(
        self, x_amz_target: XAmzTargetListDataSourcesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the data source connectors that you have created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_data_sources(x_amz_target, request_options=request_options))

    def start_data_source_sync_job2(
        self,
        x_amz_target: XAmzTargetStartDataSourceSyncJobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a synchronization job for a data source connector. If a synchronization job is already in progress,
        Amazon Kendra returns a ResourceInUseException exception. Re-syncing your data source with your index after
        modifying, adding, or deleting documents from your data source respository could take up to an hour or more,
        depending on the number of documents to sync.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceInUseException;
                ValidationException ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.start_data_source_sync_job2(x_amz_target, request_options=request_options)
        )

    def update_data_source(
        self, x_amz_target: XAmzTargetUpdateDataSourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an Amazon Kendra data source connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_data_source(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DataSourcesWithRawResponse:
        return self._with_raw_response


class AsyncDataSources:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataSourcesWithRawResponse(client, server, auth)

    async def create_data_source(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceDataSourcesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a data source connector that you want to use with an Amazon Kendra index. You specify a name, data
        source connector type and description for your data source. You also specify configuration information for the
        data source connector. CreateDataSource is a synchronous operation. The operation returns 200 if the data source
        was successfully created. Otherwise, an exception is raised. For an example of creating an index and data source
        using the Python SDK, see Getting started with Python SDK. For an example of creating an index and data source
        using the Java SDK, see Getting started with Java SDK.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceAlreadyExistException;
                ValidationException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_data_source(x_amz_target, request_options=request_options))

    async def delete_data_source(
        self, x_amz_target: XAmzTargetDeleteDataSourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an Amazon Kendra data source connector. An exception is not thrown if the data source is already
        being deleted. While the data source is being deleted, the Status field returned by a call to the
        DescribeDataSource API is set to DELETING. For more information, see Deleting Data Sources. Deleting an entire
        data source or re-syncing your index after deleting specific documents from a data source could take up to an
        hour or more, depending on the number of documents you want to delete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_data_source(x_amz_target, request_options=request_options))

    async def describe_data_source(
        self,
        x_amz_target: XAmzTargetDescribeDataSourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about an Amazon Kendra data source connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_data_source(x_amz_target, request_options=request_options))

    async def list_data_source_sync_jobs2(
        self,
        x_amz_target: XAmzTargetListDataSourceSyncJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets statistics about synchronizing a data source connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_data_source_sync_jobs2(x_amz_target, request_options=request_options)
        )

    async def list_data_sources(
        self, x_amz_target: XAmzTargetListDataSourcesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the data source connectors that you have created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_data_sources(x_amz_target, request_options=request_options))

    async def start_data_source_sync_job2(
        self,
        x_amz_target: XAmzTargetStartDataSourceSyncJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts a synchronization job for a data source connector. If a synchronization job is already in progress,
        Amazon Kendra returns a ResourceInUseException exception. Re-syncing your data source with your index after
        modifying, adding, or deleting documents from your data source respository could take up to an hour or more,
        depending on the number of documents to sync.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceInUseException;
                ValidationException ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_data_source_sync_job2(x_amz_target, request_options=request_options)
        )

    async def update_data_source(
        self, x_amz_target: XAmzTargetUpdateDataSourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates an Amazon Kendra data source connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_data_source(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDataSourcesWithRawResponse:
        return self._with_raw_response


class DataSourcesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_data_source(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceDataSourcesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDataSourceErrorBody]:
        """Creates a data source connector that you want to use with an Amazon Kendra index. You specify a name, data
        source connector type and description for your data source. You also specify configuration information for the
        data source connector. CreateDataSource is a synchronous operation. The operation returns 200 if the data source
        was successfully created. Otherwise, an exception is raised. For an example of creating an index and data source
        using the Python SDK, see Getting started with Python SDK. For an example of creating an index and data source
        using the Java SDK, see Getting started with Java SDK.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDataSource"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceDataSourcesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_data_source_error_mapper,
            request_options=request_options,
        )

    def delete_data_source(
        self, x_amz_target: XAmzTargetDeleteDataSourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDataSourceErrorBody]:
        """Deletes an Amazon Kendra data source connector. An exception is not thrown if the data source is already
        being deleted. While the data source is being deleted, the Status field returned by a call to the
        DescribeDataSource API is set to DELETING. For more information, see Deleting Data Sources. Deleting an entire
        data source or re-syncing your index after deleting specific documents from a data source could take up to an
        hour or more, depending on the number of documents you want to delete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDataSource"),
            headers=[
                param[XAmzTargetDeleteDataSourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_data_source_error_mapper,
            request_options=request_options,
        )

    def describe_data_source(
        self, x_amz_target: XAmzTargetDescribeDataSourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeDataSourceErrorBody]:
        """Gets information about an Amazon Kendra data source connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDataSource"),
            headers=[
                param[XAmzTargetDescribeDataSourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_data_source_error_mapper,
            request_options=request_options,
        )

    def list_data_source_sync_jobs2(
        self,
        x_amz_target: XAmzTargetListDataSourceSyncJobsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDataSourceSyncJobs2ErrorBody]:
        """Gets statistics about synchronizing a data source connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDataSourceSyncJobs"),
            headers=[
                param[XAmzTargetListDataSourceSyncJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_data_source_sync_jobs2_error_mapper,
            request_options=request_options,
        )

    def list_data_sources(
        self, x_amz_target: XAmzTargetListDataSourcesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDataSourcesErrorBody]:
        """Lists the data source connectors that you have created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDataSources"),
            headers=[
                param[XAmzTargetListDataSourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_data_sources_error_mapper,
            request_options=request_options,
        )

    def start_data_source_sync_job2(
        self,
        x_amz_target: XAmzTargetStartDataSourceSyncJobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartDataSourceSyncJob2ErrorBody]:
        """Starts a synchronization job for a data source connector. If a synchronization job is already in progress,
        Amazon Kendra returns a ResourceInUseException exception. Re-syncing your data source with your index after
        modifying, adding, or deleting documents from your data source respository could take up to an hour or more,
        depending on the number of documents to sync.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartDataSourceSyncJob"),
            headers=[
                param[XAmzTargetStartDataSourceSyncJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_data_source_sync_job2_error_mapper,
            request_options=request_options,
        )

    def update_data_source(
        self, x_amz_target: XAmzTargetUpdateDataSourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDataSourceErrorBody]:
        """Updates an Amazon Kendra data source connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDataSource"),
            headers=[
                param[XAmzTargetUpdateDataSourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_data_source_error_mapper,
            request_options=request_options,
        )


class AsyncDataSourcesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_data_source(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceDataSourcesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDataSourceErrorBody]:
        """Creates a data source connector that you want to use with an Amazon Kendra index. You specify a name, data
        source connector type and description for your data source. You also specify configuration information for the
        data source connector. CreateDataSource is a synchronous operation. The operation returns 200 if the data source
        was successfully created. Otherwise, an exception is raised. For an example of creating an index and data source
        using the Python SDK, see Getting started with Python SDK. For an example of creating an index and data source
        using the Java SDK, see Getting started with Java SDK.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDataSource"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceDataSourcesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_data_source_error_mapper,
            request_options=request_options,
        )

    async def delete_data_source(
        self, x_amz_target: XAmzTargetDeleteDataSourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDataSourceErrorBody]:
        """Deletes an Amazon Kendra data source connector. An exception is not thrown if the data source is already
        being deleted. While the data source is being deleted, the Status field returned by a call to the
        DescribeDataSource API is set to DELETING. For more information, see Deleting Data Sources. Deleting an entire
        data source or re-syncing your index after deleting specific documents from a data source could take up to an
        hour or more, depending on the number of documents you want to delete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDataSource"),
            headers=[
                param[XAmzTargetDeleteDataSourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_data_source_error_mapper,
            request_options=request_options,
        )

    async def describe_data_source(
        self,
        x_amz_target: XAmzTargetDescribeDataSourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDataSourceErrorBody]:
        """Gets information about an Amazon Kendra data source connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDataSource"),
            headers=[
                param[XAmzTargetDescribeDataSourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_data_source_error_mapper,
            request_options=request_options,
        )

    async def list_data_source_sync_jobs2(
        self,
        x_amz_target: XAmzTargetListDataSourceSyncJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDataSourceSyncJobs2ErrorBody]:
        """Gets statistics about synchronizing a data source connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDataSourceSyncJobs"),
            headers=[
                param[XAmzTargetListDataSourceSyncJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_data_source_sync_jobs2_error_mapper,
            request_options=request_options,
        )

    async def list_data_sources(
        self, x_amz_target: XAmzTargetListDataSourcesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDataSourcesErrorBody]:
        """Lists the data source connectors that you have created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDataSources"),
            headers=[
                param[XAmzTargetListDataSourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_data_sources_error_mapper,
            request_options=request_options,
        )

    async def start_data_source_sync_job2(
        self,
        x_amz_target: XAmzTargetStartDataSourceSyncJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartDataSourceSyncJob2ErrorBody]:
        """Starts a synchronization job for a data source connector. If a synchronization job is already in progress,
        Amazon Kendra returns a ResourceInUseException exception. Re-syncing your data source with your index after
        modifying, adding, or deleting documents from your data source respository could take up to an hour or more,
        depending on the number of documents to sync.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartDataSourceSyncJob"),
            headers=[
                param[XAmzTargetStartDataSourceSyncJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_data_source_sync_job2_error_mapper,
            request_options=request_options,
        )

    async def update_data_source(
        self, x_amz_target: XAmzTargetUpdateDataSourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDataSourceErrorBody]:
        """Updates an Amazon Kendra data source connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDataSource"),
            headers=[
                param[XAmzTargetUpdateDataSourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_data_source_error_mapper,
            request_options=request_options,
        )
