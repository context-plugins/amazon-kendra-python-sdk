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
from ..errors.create_thesaurus_error import CreateThesaurusErrorBody, create_thesaurus_error_mapper
from ..errors.delete_thesaurus_error import DeleteThesaurusErrorBody, delete_thesaurus_error_mapper
from ..errors.describe_thesaurus_error import DescribeThesaurusErrorBody, describe_thesaurus_error_mapper
from ..errors.list_thesauri2_error import ListThesauri2ErrorBody, list_thesauri2_error_mapper
from ..errors.update_thesaurus_error import UpdateThesaurusErrorBody, update_thesaurus_error_mapper
from ..models.enums.x_amz_target_aws_kendra_frontend_service_thesaurus_api import (
    XAmzTargetAwsKendraFrontendServiceThesaurusApiOrStr,
)
from ..models.enums.x_amz_target_delete_thesaurus import XAmzTargetDeleteThesaurusOrStr
from ..models.enums.x_amz_target_describe_thesaurus import XAmzTargetDescribeThesaurusOrStr
from ..models.enums.x_amz_target_list_thesauri import XAmzTargetListThesauriOrStr
from ..models.enums.x_amz_target_update_thesaurus import XAmzTargetUpdateThesaurusOrStr
from ..server.server import Server


class Thesaurus:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ThesaurusWithRawResponse(client, server, auth)

    def create_thesaurus(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceThesaurusApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a thesaurus for an index. The thesaurus contains a list of synonyms in Solr format. For an example of
        adding a thesaurus file to an index, see Adding custom synonyms to an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_thesaurus(x_amz_target, request_options=request_options))

    def delete_thesaurus(
        self, x_amz_target: XAmzTargetDeleteThesaurusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an Amazon Kendra thesaurus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_thesaurus(x_amz_target, request_options=request_options))

    def describe_thesaurus(
        self, x_amz_target: XAmzTargetDescribeThesaurusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about an Amazon Kendra thesaurus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_thesaurus(x_amz_target, request_options=request_options))

    def list_thesauri2(
        self, x_amz_target: XAmzTargetListThesauriOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the thesauri for an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_thesauri2(x_amz_target, request_options=request_options))

    def update_thesaurus(
        self, x_amz_target: XAmzTargetUpdateThesaurusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a thesaurus for an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_thesaurus(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ThesaurusWithRawResponse:
        return self._with_raw_response


class AsyncThesaurus:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncThesaurusWithRawResponse(client, server, auth)

    async def create_thesaurus(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceThesaurusApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a thesaurus for an index. The thesaurus contains a list of synonyms in Solr format. For an example of
        adding a thesaurus file to an index, see Adding custom synonyms to an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_thesaurus(x_amz_target, request_options=request_options))

    async def delete_thesaurus(
        self, x_amz_target: XAmzTargetDeleteThesaurusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an Amazon Kendra thesaurus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_thesaurus(x_amz_target, request_options=request_options))

    async def describe_thesaurus(
        self,
        x_amz_target: XAmzTargetDescribeThesaurusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about an Amazon Kendra thesaurus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_thesaurus(x_amz_target, request_options=request_options))

    async def list_thesauri2(
        self, x_amz_target: XAmzTargetListThesauriOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the thesauri for an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_thesauri2(x_amz_target, request_options=request_options))

    async def update_thesaurus(
        self, x_amz_target: XAmzTargetUpdateThesaurusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates a thesaurus for an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_thesaurus(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncThesaurusWithRawResponse:
        return self._with_raw_response


class ThesaurusWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_thesaurus(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceThesaurusApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateThesaurusErrorBody]:
        """Creates a thesaurus for an index. The thesaurus contains a list of synonyms in Solr format. For an example of
        adding a thesaurus file to an index, see Adding custom synonyms to an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateThesaurus"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceThesaurusApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_thesaurus_error_mapper,
            request_options=request_options,
        )

    def delete_thesaurus(
        self, x_amz_target: XAmzTargetDeleteThesaurusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteThesaurusErrorBody]:
        """Deletes an Amazon Kendra thesaurus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteThesaurus"),
            headers=[
                param[XAmzTargetDeleteThesaurusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_thesaurus_error_mapper,
            request_options=request_options,
        )

    def describe_thesaurus(
        self, x_amz_target: XAmzTargetDescribeThesaurusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeThesaurusErrorBody]:
        """Gets information about an Amazon Kendra thesaurus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeThesaurus"),
            headers=[
                param[XAmzTargetDescribeThesaurusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_thesaurus_error_mapper,
            request_options=request_options,
        )

    def list_thesauri2(
        self, x_amz_target: XAmzTargetListThesauriOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListThesauri2ErrorBody]:
        """Lists the thesauri for an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListThesauri"),
            headers=[
                param[XAmzTargetListThesauriOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_thesauri2_error_mapper,
            request_options=request_options,
        )

    def update_thesaurus(
        self, x_amz_target: XAmzTargetUpdateThesaurusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateThesaurusErrorBody]:
        """Updates a thesaurus for an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateThesaurus"),
            headers=[
                param[XAmzTargetUpdateThesaurusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_thesaurus_error_mapper,
            request_options=request_options,
        )


class AsyncThesaurusWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_thesaurus(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceThesaurusApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateThesaurusErrorBody]:
        """Creates a thesaurus for an index. The thesaurus contains a list of synonyms in Solr format. For an example of
        adding a thesaurus file to an index, see Adding custom synonyms to an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateThesaurus"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceThesaurusApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_thesaurus_error_mapper,
            request_options=request_options,
        )

    async def delete_thesaurus(
        self, x_amz_target: XAmzTargetDeleteThesaurusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteThesaurusErrorBody]:
        """Deletes an Amazon Kendra thesaurus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteThesaurus"),
            headers=[
                param[XAmzTargetDeleteThesaurusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_thesaurus_error_mapper,
            request_options=request_options,
        )

    async def describe_thesaurus(
        self,
        x_amz_target: XAmzTargetDescribeThesaurusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeThesaurusErrorBody]:
        """Gets information about an Amazon Kendra thesaurus.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeThesaurus"),
            headers=[
                param[XAmzTargetDescribeThesaurusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_thesaurus_error_mapper,
            request_options=request_options,
        )

    async def list_thesauri2(
        self, x_amz_target: XAmzTargetListThesauriOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListThesauri2ErrorBody]:
        """Lists the thesauri for an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListThesauri"),
            headers=[
                param[XAmzTargetListThesauriOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_thesauri2_error_mapper,
            request_options=request_options,
        )

    async def update_thesaurus(
        self, x_amz_target: XAmzTargetUpdateThesaurusOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateThesaurusErrorBody]:
        """Updates a thesaurus for an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateThesaurus"),
            headers=[
                param[XAmzTargetUpdateThesaurusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_thesaurus_error_mapper,
            request_options=request_options,
        )
