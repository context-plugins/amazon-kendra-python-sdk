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
from ..errors.get_query_suggestions_error import GetQuerySuggestionsErrorBody, get_query_suggestions_error_mapper
from ..models.enums.x_amz_target_aws_kendra_frontend_service_query_suggestions_api import (
    XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApiOrStr,
)
from ..server.server import Server


class QuerySuggestions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = QuerySuggestionsWithRawResponse(client, server, auth)

    def get_query_suggestions(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Fetches the queries that are suggested to your users. GetQuerySuggestions is currently not supported in the
        Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_query_suggestions(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> QuerySuggestionsWithRawResponse:
        return self._with_raw_response


class AsyncQuerySuggestions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncQuerySuggestionsWithRawResponse(client, server, auth)

    async def get_query_suggestions(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Fetches the queries that are suggested to your users. GetQuerySuggestions is currently not supported in the
        Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_query_suggestions(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncQuerySuggestionsWithRawResponse:
        return self._with_raw_response


class QuerySuggestionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_query_suggestions(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetQuerySuggestionsErrorBody]:
        """Fetches the queries that are suggested to your users. GetQuerySuggestions is currently not supported in the
        Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetQuerySuggestions"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_query_suggestions_error_mapper,
            request_options=request_options,
        )


class AsyncQuerySuggestionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_query_suggestions(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetQuerySuggestionsErrorBody]:
        """Fetches the queries that are suggested to your users. GetQuerySuggestions is currently not supported in the
        Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetQuerySuggestions"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_query_suggestions_error_mapper,
            request_options=request_options,
        )
