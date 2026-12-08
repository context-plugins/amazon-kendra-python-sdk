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
from ..errors.list_data_source_sync_jobs_error import (
    ListDataSourceSyncJobsErrorBody,
    list_data_source_sync_jobs_error_mapper,
)
from ..errors.start_data_source_sync_job_error import (
    StartDataSourceSyncJobErrorBody,
    start_data_source_sync_job_error_mapper,
)
from ..errors.stop_data_source_sync_job_error import (
    StopDataSourceSyncJobErrorBody,
    stop_data_source_sync_job_error_mapper,
)
from ..models.enums.x_amz_target_aws_kendra_frontend_service_data_source_sync_job_api import (
    XAmzTargetAwsKendraFrontendServiceDataSourceSyncJobApiOrStr,
)
from ..models.enums.x_amz_target_start_data_source_sync_job import XAmzTargetStartDataSourceSyncJobOrStr
from ..models.enums.x_amz_target_stop_data_source_sync_job import XAmzTargetStopDataSourceSyncJobOrStr
from ..server.server import Server


class DataSourceSyncJobApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataSourceSyncJobApiWithRawResponse(client, server, auth)

    def list_data_source_sync_jobs(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceDataSourceSyncJobApiOrStr,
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
        return unwrap(self._with_raw_response.list_data_source_sync_jobs(x_amz_target, request_options=request_options))

    def start_data_source_sync_job(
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
        return unwrap(self._with_raw_response.start_data_source_sync_job(x_amz_target, request_options=request_options))

    def stop_data_source_sync_job(
        self, x_amz_target: XAmzTargetStopDataSourceSyncJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stops a synchronization job that is currently running. You can't stop a scheduled synchronization job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_data_source_sync_job(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DataSourceSyncJobApiWithRawResponse:
        return self._with_raw_response


class AsyncDataSourceSyncJobApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataSourceSyncJobApiWithRawResponse(client, server, auth)

    async def list_data_source_sync_jobs(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceDataSourceSyncJobApiOrStr,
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
            await self._with_raw_response.list_data_source_sync_jobs(x_amz_target, request_options=request_options)
        )

    async def start_data_source_sync_job(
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
            await self._with_raw_response.start_data_source_sync_job(x_amz_target, request_options=request_options)
        )

    async def stop_data_source_sync_job(
        self,
        x_amz_target: XAmzTargetStopDataSourceSyncJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops a synchronization job that is currently running. You can't stop a scheduled synchronization job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.stop_data_source_sync_job(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDataSourceSyncJobApiWithRawResponse:
        return self._with_raw_response


class DataSourceSyncJobApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_data_source_sync_jobs(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceDataSourceSyncJobApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDataSourceSyncJobsErrorBody]:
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
                param[XAmzTargetAwsKendraFrontendServiceDataSourceSyncJobApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_data_source_sync_jobs_error_mapper,
            request_options=request_options,
        )

    def start_data_source_sync_job(
        self,
        x_amz_target: XAmzTargetStartDataSourceSyncJobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartDataSourceSyncJobErrorBody]:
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
            error_mapper=start_data_source_sync_job_error_mapper,
            request_options=request_options,
        )

    def stop_data_source_sync_job(
        self, x_amz_target: XAmzTargetStopDataSourceSyncJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopDataSourceSyncJobErrorBody]:
        """Stops a synchronization job that is currently running. You can't stop a scheduled synchronization job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopDataSourceSyncJob"),
            headers=[
                param[XAmzTargetStopDataSourceSyncJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_data_source_sync_job_error_mapper,
            request_options=request_options,
        )


class AsyncDataSourceSyncJobApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_data_source_sync_jobs(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceDataSourceSyncJobApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDataSourceSyncJobsErrorBody]:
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
                param[XAmzTargetAwsKendraFrontendServiceDataSourceSyncJobApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_data_source_sync_jobs_error_mapper,
            request_options=request_options,
        )

    async def start_data_source_sync_job(
        self,
        x_amz_target: XAmzTargetStartDataSourceSyncJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartDataSourceSyncJobErrorBody]:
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
            error_mapper=start_data_source_sync_job_error_mapper,
            request_options=request_options,
        )

    async def stop_data_source_sync_job(
        self,
        x_amz_target: XAmzTargetStopDataSourceSyncJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopDataSourceSyncJobErrorBody]:
        """Stops a synchronization job that is currently running. You can't stop a scheduled synchronization job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopDataSourceSyncJob"),
            headers=[
                param[XAmzTargetStopDataSourceSyncJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_data_source_sync_job_error_mapper,
            request_options=request_options,
        )
