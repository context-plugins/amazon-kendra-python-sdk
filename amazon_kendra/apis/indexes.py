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
from ..errors.create_index_error import CreateIndexErrorBody, create_index_error_mapper
from ..errors.delete_index_error import DeleteIndexErrorBody, delete_index_error_mapper
from ..errors.describe_index_error import DescribeIndexErrorBody, describe_index_error_mapper
from ..errors.update_index_error import UpdateIndexErrorBody, update_index_error_mapper
from ..models.enums.x_amz_target_aws_kendra_frontend_service_indexes_api import (
    XAmzTargetAwsKendraFrontendServiceIndexesApiOrStr,
)
from ..models.enums.x_amz_target_delete_index import XAmzTargetDeleteIndexOrStr
from ..models.enums.x_amz_target_describe_index import XAmzTargetDescribeIndexOrStr
from ..models.enums.x_amz_target_update_index import XAmzTargetUpdateIndexOrStr
from ..server.server import Server


class Indexes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IndexesWithRawResponse(client, server, auth)

    def create_index(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceIndexesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Amazon Kendra index. Index creation is an asynchronous API. To determine if index creation has
        completed, check the Status field returned from a call to DescribeIndex. The Status field is set to ACTIVE when
        the index is ready to use. Once the index is active, you can index your documents using the BatchPutDocument API
        or using one of the supported data sources. For an example of creating an index and data source using the Python
        SDK, see Getting started with Python SDK. For an example of creating an index and data source using the Java
        SDK, see Getting started with Java SDK.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceAlreadyExistException;
                ValidationException ServiceQuotaExceededException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_index(x_amz_target, request_options=request_options))

    def delete_index(
        self, x_amz_target: XAmzTargetDeleteIndexOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an Amazon Kendra index. An exception is not thrown if the index is already being deleted. While the
        index is being deleted, the Status field returned by a call to the DescribeIndex API is set to DELETING.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_index(x_amz_target, request_options=request_options))

    def describe_index(
        self, x_amz_target: XAmzTargetDescribeIndexOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about an Amazon Kendra index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_index(x_amz_target, request_options=request_options))

    def update_index(
        self, x_amz_target: XAmzTargetUpdateIndexOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an Amazon Kendra index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_index(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> IndexesWithRawResponse:
        return self._with_raw_response


class AsyncIndexes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIndexesWithRawResponse(client, server, auth)

    async def create_index(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceIndexesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Amazon Kendra index. Index creation is an asynchronous API. To determine if index creation has
        completed, check the Status field returned from a call to DescribeIndex. The Status field is set to ACTIVE when
        the index is ready to use. Once the index is active, you can index your documents using the BatchPutDocument API
        or using one of the supported data sources. For an example of creating an index and data source using the Python
        SDK, see Getting started with Python SDK. For an example of creating an index and data source using the Java
        SDK, see Getting started with Java SDK.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceAlreadyExistException;
                ValidationException ServiceQuotaExceededException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_index(x_amz_target, request_options=request_options))

    async def delete_index(
        self, x_amz_target: XAmzTargetDeleteIndexOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an Amazon Kendra index. An exception is not thrown if the index is already being deleted. While the
        index is being deleted, the Status field returned by a call to the DescribeIndex API is set to DELETING.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_index(x_amz_target, request_options=request_options))

    async def describe_index(
        self, x_amz_target: XAmzTargetDescribeIndexOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about an Amazon Kendra index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_index(x_amz_target, request_options=request_options))

    async def update_index(
        self, x_amz_target: XAmzTargetUpdateIndexOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates an Amazon Kendra index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_index(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncIndexesWithRawResponse:
        return self._with_raw_response


class IndexesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_index(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceIndexesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateIndexErrorBody]:
        """Creates an Amazon Kendra index. Index creation is an asynchronous API. To determine if index creation has
        completed, check the Status field returned from a call to DescribeIndex. The Status field is set to ACTIVE when
        the index is ready to use. Once the index is active, you can index your documents using the BatchPutDocument API
        or using one of the supported data sources. For an example of creating an index and data source using the Python
        SDK, see Getting started with Python SDK. For an example of creating an index and data source using the Java
        SDK, see Getting started with Java SDK.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateIndex"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceIndexesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_index_error_mapper,
            request_options=request_options,
        )

    def delete_index(
        self, x_amz_target: XAmzTargetDeleteIndexOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteIndexErrorBody]:
        """Deletes an Amazon Kendra index. An exception is not thrown if the index is already being deleted. While the
        index is being deleted, the Status field returned by a call to the DescribeIndex API is set to DELETING.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteIndex"),
            headers=[
                param[XAmzTargetDeleteIndexOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_index_error_mapper,
            request_options=request_options,
        )

    def describe_index(
        self, x_amz_target: XAmzTargetDescribeIndexOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeIndexErrorBody]:
        """Gets information about an Amazon Kendra index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeIndex"),
            headers=[
                param[XAmzTargetDescribeIndexOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_index_error_mapper,
            request_options=request_options,
        )

    def update_index(
        self, x_amz_target: XAmzTargetUpdateIndexOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateIndexErrorBody]:
        """Updates an Amazon Kendra index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateIndex"),
            headers=[
                param[XAmzTargetUpdateIndexOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_index_error_mapper,
            request_options=request_options,
        )


class AsyncIndexesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_index(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceIndexesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateIndexErrorBody]:
        """Creates an Amazon Kendra index. Index creation is an asynchronous API. To determine if index creation has
        completed, check the Status field returned from a call to DescribeIndex. The Status field is set to ACTIVE when
        the index is ready to use. Once the index is active, you can index your documents using the BatchPutDocument API
        or using one of the supported data sources. For an example of creating an index and data source using the Python
        SDK, see Getting started with Python SDK. For an example of creating an index and data source using the Java
        SDK, see Getting started with Java SDK.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateIndex"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceIndexesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_index_error_mapper,
            request_options=request_options,
        )

    async def delete_index(
        self, x_amz_target: XAmzTargetDeleteIndexOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteIndexErrorBody]:
        """Deletes an Amazon Kendra index. An exception is not thrown if the index is already being deleted. While the
        index is being deleted, the Status field returned by a call to the DescribeIndex API is set to DELETING.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteIndex"),
            headers=[
                param[XAmzTargetDeleteIndexOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_index_error_mapper,
            request_options=request_options,
        )

    async def describe_index(
        self, x_amz_target: XAmzTargetDescribeIndexOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeIndexErrorBody]:
        """Gets information about an Amazon Kendra index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeIndex"),
            headers=[
                param[XAmzTargetDescribeIndexOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_index_error_mapper,
            request_options=request_options,
        )

    async def update_index(
        self, x_amz_target: XAmzTargetUpdateIndexOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateIndexErrorBody]:
        """Updates an Amazon Kendra index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateIndex"),
            headers=[
                param[XAmzTargetUpdateIndexOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_index_error_mapper,
            request_options=request_options,
        )
