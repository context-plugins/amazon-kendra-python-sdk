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
from ..errors.batch_delete_featured_results_set_error import (
    BatchDeleteFeaturedResultsSetErrorBody,
    batch_delete_featured_results_set_error_mapper,
)
from ..errors.create_featured_results_set_error import (
    CreateFeaturedResultsSetErrorBody,
    create_featured_results_set_error_mapper,
)
from ..errors.describe_featured_results_set_error import (
    DescribeFeaturedResultsSetErrorBody,
    describe_featured_results_set_error_mapper,
)
from ..errors.list_featured_results_sets_error import (
    ListFeaturedResultsSetsErrorBody,
    list_featured_results_sets_error_mapper,
)
from ..errors.update_featured_results_set_error import (
    UpdateFeaturedResultsSetErrorBody,
    update_featured_results_set_error_mapper,
)
from ..models.enums.x_amz_target_aws_kendra_frontend_service_featured_results_set_api import (
    XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApiOrStr,
)
from ..models.enums.x_amz_target_create_featured_results_set import XAmzTargetCreateFeaturedResultsSetOrStr
from ..models.enums.x_amz_target_describe_featured_results_set import XAmzTargetDescribeFeaturedResultsSetOrStr
from ..models.enums.x_amz_target_list_featured_results_sets import XAmzTargetListFeaturedResultsSetsOrStr
from ..models.enums.x_amz_target_update_featured_results_set import XAmzTargetUpdateFeaturedResultsSetOrStr
from ..server.server import Server


class FeaturedResultsSetApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FeaturedResultsSetApiWithRawResponse(client, server, auth)

    def batch_delete_featured_results_set(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes one or more sets of featured results. Features results are placed above all other results for certain
        queries. If there's an exact match of a query, then one or more specific documents are featured in the search
        results.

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
            self._with_raw_response.batch_delete_featured_results_set(x_amz_target, request_options=request_options)
        )

    def create_featured_results_set(
        self,
        x_amz_target: XAmzTargetCreateFeaturedResultsSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a set of featured results to display at the top of the search results page. Featured results are
        placed above all other results for certain queries. You map specific queries to specific documents for featuring
        in the results. If a query contains an exact match, then one or more specific documents are featured in the
        search results. You can create up to 50 sets of featured results per index. You can request to increase this
        limit by contacting Support.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; FeaturedResultsConflictException InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_featured_results_set(x_amz_target, request_options=request_options)
        )

    def describe_featured_results_set(
        self,
        x_amz_target: XAmzTargetDescribeFeaturedResultsSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about a set of featured results. Features results are placed above all other results for
        certain queries. If there's an exact match of a query, then one or more specific documents are featured in the
        search results.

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
            self._with_raw_response.describe_featured_results_set(x_amz_target, request_options=request_options)
        )

    def list_featured_results_sets(
        self,
        x_amz_target: XAmzTargetListFeaturedResultsSetsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all your sets of featured results for a given index. Features results are placed above all other
        results for certain queries. If there's an exact match of a query, then one or more specific documents are
        featured in the search results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_featured_results_sets(x_amz_target, request_options=request_options))

    def update_featured_results_set(
        self,
        x_amz_target: XAmzTargetUpdateFeaturedResultsSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a set of featured results. Features results are placed above all other results for certain queries.
        You map specific queries to specific documents for featuring in the results. If a query contains an exact match
        of a query, then one or more specific documents are featured in the search results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException FeaturedResultsConflictException InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_featured_results_set(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> FeaturedResultsSetApiWithRawResponse:
        return self._with_raw_response


class AsyncFeaturedResultsSetApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFeaturedResultsSetApiWithRawResponse(client, server, auth)

    async def batch_delete_featured_results_set(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes one or more sets of featured results. Features results are placed above all other results for certain
        queries. If there's an exact match of a query, then one or more specific documents are featured in the search
        results.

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
            await self._with_raw_response.batch_delete_featured_results_set(
                x_amz_target, request_options=request_options
            ),
        )

    async def create_featured_results_set(
        self,
        x_amz_target: XAmzTargetCreateFeaturedResultsSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a set of featured results to display at the top of the search results page. Featured results are
        placed above all other results for certain queries. You map specific queries to specific documents for featuring
        in the results. If a query contains an exact match, then one or more specific documents are featured in the
        search results. You can create up to 50 sets of featured results per index. You can request to increase this
        limit by contacting Support.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; FeaturedResultsConflictException InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_featured_results_set(x_amz_target, request_options=request_options)
        )

    async def describe_featured_results_set(
        self,
        x_amz_target: XAmzTargetDescribeFeaturedResultsSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about a set of featured results. Features results are placed above all other results for
        certain queries. If there's an exact match of a query, then one or more specific documents are featured in the
        search results.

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
            await self._with_raw_response.describe_featured_results_set(x_amz_target, request_options=request_options)
        )

    async def list_featured_results_sets(
        self,
        x_amz_target: XAmzTargetListFeaturedResultsSetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all your sets of featured results for a given index. Features results are placed above all other
        results for certain queries. If there's an exact match of a query, then one or more specific documents are
        featured in the search results.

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
            await self._with_raw_response.list_featured_results_sets(x_amz_target, request_options=request_options)
        )

    async def update_featured_results_set(
        self,
        x_amz_target: XAmzTargetUpdateFeaturedResultsSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a set of featured results. Features results are placed above all other results for certain queries.
        You map specific queries to specific documents for featuring in the results. If a query contains an exact match
        of a query, then one or more specific documents are featured in the search results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException FeaturedResultsConflictException InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_featured_results_set(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncFeaturedResultsSetApiWithRawResponse:
        return self._with_raw_response


class FeaturedResultsSetApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_delete_featured_results_set(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDeleteFeaturedResultsSetErrorBody]:
        """Removes one or more sets of featured results. Features results are placed above all other results for certain
        queries. If there's an exact match of a query, then one or more specific documents are featured in the search
        results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchDeleteFeaturedResultsSet"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_delete_featured_results_set_error_mapper,
            request_options=request_options,
        )

    def create_featured_results_set(
        self,
        x_amz_target: XAmzTargetCreateFeaturedResultsSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateFeaturedResultsSetErrorBody]:
        """Creates a set of featured results to display at the top of the search results page. Featured results are
        placed above all other results for certain queries. You map specific queries to specific documents for featuring
        in the results. If a query contains an exact match, then one or more specific documents are featured in the
        search results. You can create up to 50 sets of featured results per index. You can request to increase this
        limit by contacting Support.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateFeaturedResultsSet"),
            headers=[
                param[XAmzTargetCreateFeaturedResultsSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_featured_results_set_error_mapper,
            request_options=request_options,
        )

    def describe_featured_results_set(
        self,
        x_amz_target: XAmzTargetDescribeFeaturedResultsSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFeaturedResultsSetErrorBody]:
        """Gets information about a set of featured results. Features results are placed above all other results for
        certain queries. If there's an exact match of a query, then one or more specific documents are featured in the
        search results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFeaturedResultsSet"),
            headers=[
                param[XAmzTargetDescribeFeaturedResultsSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_featured_results_set_error_mapper,
            request_options=request_options,
        )

    def list_featured_results_sets(
        self,
        x_amz_target: XAmzTargetListFeaturedResultsSetsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListFeaturedResultsSetsErrorBody]:
        """Lists all your sets of featured results for a given index. Features results are placed above all other
        results for certain queries. If there's an exact match of a query, then one or more specific documents are
        featured in the search results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFeaturedResultsSets"),
            headers=[
                param[XAmzTargetListFeaturedResultsSetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_featured_results_sets_error_mapper,
            request_options=request_options,
        )

    def update_featured_results_set(
        self,
        x_amz_target: XAmzTargetUpdateFeaturedResultsSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateFeaturedResultsSetErrorBody]:
        """Updates a set of featured results. Features results are placed above all other results for certain queries.
        You map specific queries to specific documents for featuring in the results. If a query contains an exact match
        of a query, then one or more specific documents are featured in the search results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFeaturedResultsSet"),
            headers=[
                param[XAmzTargetUpdateFeaturedResultsSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_featured_results_set_error_mapper,
            request_options=request_options,
        )


class AsyncFeaturedResultsSetApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_delete_featured_results_set(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDeleteFeaturedResultsSetErrorBody]:
        """Removes one or more sets of featured results. Features results are placed above all other results for certain
        queries. If there's an exact match of a query, then one or more specific documents are featured in the search
        results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchDeleteFeaturedResultsSet"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_delete_featured_results_set_error_mapper,
            request_options=request_options,
        )

    async def create_featured_results_set(
        self,
        x_amz_target: XAmzTargetCreateFeaturedResultsSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateFeaturedResultsSetErrorBody]:
        """Creates a set of featured results to display at the top of the search results page. Featured results are
        placed above all other results for certain queries. You map specific queries to specific documents for featuring
        in the results. If a query contains an exact match, then one or more specific documents are featured in the
        search results. You can create up to 50 sets of featured results per index. You can request to increase this
        limit by contacting Support.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateFeaturedResultsSet"),
            headers=[
                param[XAmzTargetCreateFeaturedResultsSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_featured_results_set_error_mapper,
            request_options=request_options,
        )

    async def describe_featured_results_set(
        self,
        x_amz_target: XAmzTargetDescribeFeaturedResultsSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFeaturedResultsSetErrorBody]:
        """Gets information about a set of featured results. Features results are placed above all other results for
        certain queries. If there's an exact match of a query, then one or more specific documents are featured in the
        search results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFeaturedResultsSet"),
            headers=[
                param[XAmzTargetDescribeFeaturedResultsSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_featured_results_set_error_mapper,
            request_options=request_options,
        )

    async def list_featured_results_sets(
        self,
        x_amz_target: XAmzTargetListFeaturedResultsSetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListFeaturedResultsSetsErrorBody]:
        """Lists all your sets of featured results for a given index. Features results are placed above all other
        results for certain queries. If there's an exact match of a query, then one or more specific documents are
        featured in the search results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFeaturedResultsSets"),
            headers=[
                param[XAmzTargetListFeaturedResultsSetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_featured_results_sets_error_mapper,
            request_options=request_options,
        )

    async def update_featured_results_set(
        self,
        x_amz_target: XAmzTargetUpdateFeaturedResultsSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateFeaturedResultsSetErrorBody]:
        """Updates a set of featured results. Features results are placed above all other results for certain queries.
        You map specific queries to specific documents for featuring in the results. If a query contains an exact match
        of a query, then one or more specific documents are featured in the search results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateFeaturedResultsSet"),
            headers=[
                param[XAmzTargetUpdateFeaturedResultsSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_featured_results_set_error_mapper,
            request_options=request_options,
        )
