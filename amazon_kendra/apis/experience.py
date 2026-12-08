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
from ..errors.create_experience_error import CreateExperienceErrorBody, create_experience_error_mapper
from ..errors.delete_experience_error import DeleteExperienceErrorBody, delete_experience_error_mapper
from ..errors.describe_experience_error import DescribeExperienceErrorBody, describe_experience_error_mapper
from ..errors.list_experiences_error import ListExperiencesErrorBody, list_experiences_error_mapper
from ..errors.update_experience_error import UpdateExperienceErrorBody, update_experience_error_mapper
from ..models.enums.x_amz_target_aws_kendra_frontend_service_experience_api import (
    XAmzTargetAwsKendraFrontendServiceExperienceApiOrStr,
)
from ..models.enums.x_amz_target_delete_experience import XAmzTargetDeleteExperienceOrStr
from ..models.enums.x_amz_target_describe_experience import XAmzTargetDescribeExperienceOrStr
from ..models.enums.x_amz_target_list_experiences import XAmzTargetListExperiencesOrStr
from ..models.enums.x_amz_target_update_experience import XAmzTargetUpdateExperienceOrStr
from ..server.server import Server


class Experience:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ExperienceWithRawResponse(client, server, auth)

    def create_experience(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceExperienceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Amazon Kendra experience such as a search application. For more information on creating a search
        application experience, including using the Python and Java SDKs, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_experience(x_amz_target, request_options=request_options))

    def delete_experience(
        self, x_amz_target: XAmzTargetDeleteExperienceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes your Amazon Kendra experience such as a search application. For more information on creating a search
        application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_experience(x_amz_target, request_options=request_options))

    def describe_experience(
        self, x_amz_target: XAmzTargetDescribeExperienceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about your Amazon Kendra experience such as a search application. For more information on
        creating a search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_experience(x_amz_target, request_options=request_options))

    def list_experiences(
        self, x_amz_target: XAmzTargetListExperiencesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists one or more Amazon Kendra experiences. You can create an Amazon Kendra experience such as a search
        application. For more information on creating a search application experience, see Building a search experience
        with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_experiences(x_amz_target, request_options=request_options))

    def update_experience(
        self, x_amz_target: XAmzTargetUpdateExperienceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates your Amazon Kendra experience such as a search application. For more information on creating a search
        application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_experience(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ExperienceWithRawResponse:
        return self._with_raw_response


class AsyncExperience:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncExperienceWithRawResponse(client, server, auth)

    async def create_experience(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceExperienceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Amazon Kendra experience such as a search application. For more information on creating a search
        application experience, including using the Python and Java SDKs, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_experience(x_amz_target, request_options=request_options))

    async def delete_experience(
        self, x_amz_target: XAmzTargetDeleteExperienceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes your Amazon Kendra experience such as a search application. For more information on creating a search
        application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_experience(x_amz_target, request_options=request_options))

    async def describe_experience(
        self,
        x_amz_target: XAmzTargetDescribeExperienceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about your Amazon Kendra experience such as a search application. For more information on
        creating a search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_experience(x_amz_target, request_options=request_options))

    async def list_experiences(
        self, x_amz_target: XAmzTargetListExperiencesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists one or more Amazon Kendra experiences. You can create an Amazon Kendra experience such as a search
        application. For more information on creating a search application experience, see Building a search experience
        with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_experiences(x_amz_target, request_options=request_options))

    async def update_experience(
        self, x_amz_target: XAmzTargetUpdateExperienceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates your Amazon Kendra experience such as a search application. For more information on creating a search
        application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_experience(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncExperienceWithRawResponse:
        return self._with_raw_response


class ExperienceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_experience(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceExperienceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateExperienceErrorBody]:
        """Creates an Amazon Kendra experience such as a search application. For more information on creating a search
        application experience, including using the Python and Java SDKs, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateExperience"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceExperienceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_experience_error_mapper,
            request_options=request_options,
        )

    def delete_experience(
        self, x_amz_target: XAmzTargetDeleteExperienceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteExperienceErrorBody]:
        """Deletes your Amazon Kendra experience such as a search application. For more information on creating a search
        application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteExperience"),
            headers=[
                param[XAmzTargetDeleteExperienceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_experience_error_mapper,
            request_options=request_options,
        )

    def describe_experience(
        self, x_amz_target: XAmzTargetDescribeExperienceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeExperienceErrorBody]:
        """Gets information about your Amazon Kendra experience such as a search application. For more information on
        creating a search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeExperience"),
            headers=[
                param[XAmzTargetDescribeExperienceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_experience_error_mapper,
            request_options=request_options,
        )

    def list_experiences(
        self, x_amz_target: XAmzTargetListExperiencesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListExperiencesErrorBody]:
        """Lists one or more Amazon Kendra experiences. You can create an Amazon Kendra experience such as a search
        application. For more information on creating a search application experience, see Building a search experience
        with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListExperiences"),
            headers=[
                param[XAmzTargetListExperiencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_experiences_error_mapper,
            request_options=request_options,
        )

    def update_experience(
        self, x_amz_target: XAmzTargetUpdateExperienceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateExperienceErrorBody]:
        """Updates your Amazon Kendra experience such as a search application. For more information on creating a search
        application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateExperience"),
            headers=[
                param[XAmzTargetUpdateExperienceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_experience_error_mapper,
            request_options=request_options,
        )


class AsyncExperienceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_experience(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceExperienceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateExperienceErrorBody]:
        """Creates an Amazon Kendra experience such as a search application. For more information on creating a search
        application experience, including using the Python and Java SDKs, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateExperience"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceExperienceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_experience_error_mapper,
            request_options=request_options,
        )

    async def delete_experience(
        self, x_amz_target: XAmzTargetDeleteExperienceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteExperienceErrorBody]:
        """Deletes your Amazon Kendra experience such as a search application. For more information on creating a search
        application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteExperience"),
            headers=[
                param[XAmzTargetDeleteExperienceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_experience_error_mapper,
            request_options=request_options,
        )

    async def describe_experience(
        self,
        x_amz_target: XAmzTargetDescribeExperienceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeExperienceErrorBody]:
        """Gets information about your Amazon Kendra experience such as a search application. For more information on
        creating a search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeExperience"),
            headers=[
                param[XAmzTargetDescribeExperienceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_experience_error_mapper,
            request_options=request_options,
        )

    async def list_experiences(
        self, x_amz_target: XAmzTargetListExperiencesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListExperiencesErrorBody]:
        """Lists one or more Amazon Kendra experiences. You can create an Amazon Kendra experience such as a search
        application. For more information on creating a search application experience, see Building a search experience
        with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListExperiences"),
            headers=[
                param[XAmzTargetListExperiencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_experiences_error_mapper,
            request_options=request_options,
        )

    async def update_experience(
        self, x_amz_target: XAmzTargetUpdateExperienceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateExperienceErrorBody]:
        """Updates your Amazon Kendra experience such as a search application. For more information on creating a search
        application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateExperience"),
            headers=[
                param[XAmzTargetUpdateExperienceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_experience_error_mapper,
            request_options=request_options,
        )
