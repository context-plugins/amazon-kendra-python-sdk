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
from ..errors.create_query_suggestions_block_list_error import (
    CreateQuerySuggestionsBlockListErrorBody,
    create_query_suggestions_block_list_error_mapper,
)
from ..errors.delete_query_suggestions_block_list_error import (
    DeleteQuerySuggestionsBlockListErrorBody,
    delete_query_suggestions_block_list_error_mapper,
)
from ..errors.describe_query_suggestions_block_list_error import (
    DescribeQuerySuggestionsBlockListErrorBody,
    describe_query_suggestions_block_list_error_mapper,
)
from ..errors.list_query_suggestions_block_lists_error import (
    ListQuerySuggestionsBlockListsErrorBody,
    list_query_suggestions_block_lists_error_mapper,
)
from ..errors.update_query_suggestions_block_list_error import (
    UpdateQuerySuggestionsBlockListErrorBody,
    update_query_suggestions_block_list_error_mapper,
)
from ..models.enums.x_amz_target_aws_kendra_frontend_service_query_suggestions_block_list_api import (
    XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApiOrStr,
)
from ..models.enums.x_amz_target_delete_query_suggestions_block_list import (
    XAmzTargetDeleteQuerySuggestionsBlockListOrStr,
)
from ..models.enums.x_amz_target_describe_query_suggestions_block_list import (
    XAmzTargetDescribeQuerySuggestionsBlockListOrStr,
)
from ..models.enums.x_amz_target_list_query_suggestions_block_lists import XAmzTargetListQuerySuggestionsBlockListsOrStr
from ..models.enums.x_amz_target_update_query_suggestions_block_list import (
    XAmzTargetUpdateQuerySuggestionsBlockListOrStr,
)
from ..server.server import Server


class QuerySuggestionsBlockList:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = QuerySuggestionsBlockListWithRawResponse(client, server, auth)

    def create_query_suggestions_block_list(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a block list to exlcude certain queries from suggestions. Any query that contains words or phrases
        specified in the block list is blocked or filtered out from being shown as a suggestion. You need to provide the
        file location of your block list text file in your S3 bucket. In your text file, enter each block word or phrase
        on a separate line. For information on the current quota limits for block lists, see Quotas for Amazon Kendra.
        CreateQuerySuggestionsBlockList is currently not supported in the Amazon Web Services GovCloud (US-West) region.
        For an example of creating a block list for query suggestions using the Python SDK, see Query suggestions block
        list.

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
            self._with_raw_response.create_query_suggestions_block_list(x_amz_target, request_options=request_options)
        )

    def delete_query_suggestions_block_list(
        self,
        x_amz_target: XAmzTargetDeleteQuerySuggestionsBlockListOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a block list used for query suggestions for an index. A deleted block list might not take effect
        right away. Amazon Kendra needs to refresh the entire suggestions list to add back the queries that were
        previously blocked. DeleteQuerySuggestionsBlockList is currently not supported in the Amazon Web Services
        GovCloud (US-West) region.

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
            self._with_raw_response.delete_query_suggestions_block_list(x_amz_target, request_options=request_options)
        )

    def describe_query_suggestions_block_list(
        self,
        x_amz_target: XAmzTargetDescribeQuerySuggestionsBlockListOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about a block list used for query suggestions for an index. This is used to check the
        current settings that are applied to a block list. DescribeQuerySuggestionsBlockList is currently not supported
        in the Amazon Web Services GovCloud (US-West) region.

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
            self._with_raw_response.describe_query_suggestions_block_list(x_amz_target, request_options=request_options)
        )

    def list_query_suggestions_block_lists(
        self,
        x_amz_target: XAmzTargetListQuerySuggestionsBlockListsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the block lists used for query suggestions for an index. For information on the current quota limits
        for block lists, see Quotas for Amazon Kendra. ListQuerySuggestionsBlockLists is currently not supported in the
        Amazon Web Services GovCloud (US-West) region.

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
            self._with_raw_response.list_query_suggestions_block_lists(x_amz_target, request_options=request_options)
        )

    def update_query_suggestions_block_list(
        self,
        x_amz_target: XAmzTargetUpdateQuerySuggestionsBlockListOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a block list used for query suggestions for an index. Updates to a block list might not take effect
        right away. Amazon Kendra needs to refresh the entire suggestions list to apply any updates to the block list.
        Other changes not related to the block list apply immediately. If a block list is updating, then you need to
        wait for the first update to finish before submitting another update. Amazon Kendra supports partial updates, so
        you only need to provide the fields you want to update. UpdateQuerySuggestionsBlockList is currently not
        supported in the Amazon Web Services GovCloud (US-West) region.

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
            self._with_raw_response.update_query_suggestions_block_list(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> QuerySuggestionsBlockListWithRawResponse:
        return self._with_raw_response


class AsyncQuerySuggestionsBlockList:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncQuerySuggestionsBlockListWithRawResponse(client, server, auth)

    async def create_query_suggestions_block_list(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a block list to exlcude certain queries from suggestions. Any query that contains words or phrases
        specified in the block list is blocked or filtered out from being shown as a suggestion. You need to provide the
        file location of your block list text file in your S3 bucket. In your text file, enter each block word or phrase
        on a separate line. For information on the current quota limits for block lists, see Quotas for Amazon Kendra.
        CreateQuerySuggestionsBlockList is currently not supported in the Amazon Web Services GovCloud (US-West) region.
        For an example of creating a block list for query suggestions using the Python SDK, see Query suggestions block
        list.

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
            await self._with_raw_response.create_query_suggestions_block_list(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_query_suggestions_block_list(
        self,
        x_amz_target: XAmzTargetDeleteQuerySuggestionsBlockListOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a block list used for query suggestions for an index. A deleted block list might not take effect
        right away. Amazon Kendra needs to refresh the entire suggestions list to add back the queries that were
        previously blocked. DeleteQuerySuggestionsBlockList is currently not supported in the Amazon Web Services
        GovCloud (US-West) region.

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
            await self._with_raw_response.delete_query_suggestions_block_list(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_query_suggestions_block_list(
        self,
        x_amz_target: XAmzTargetDescribeQuerySuggestionsBlockListOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about a block list used for query suggestions for an index. This is used to check the
        current settings that are applied to a block list. DescribeQuerySuggestionsBlockList is currently not supported
        in the Amazon Web Services GovCloud (US-West) region.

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
            await self._with_raw_response.describe_query_suggestions_block_list(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_query_suggestions_block_lists(
        self,
        x_amz_target: XAmzTargetListQuerySuggestionsBlockListsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the block lists used for query suggestions for an index. For information on the current quota limits
        for block lists, see Quotas for Amazon Kendra. ListQuerySuggestionsBlockLists is currently not supported in the
        Amazon Web Services GovCloud (US-West) region.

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
            await self._with_raw_response.list_query_suggestions_block_lists(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_query_suggestions_block_list(
        self,
        x_amz_target: XAmzTargetUpdateQuerySuggestionsBlockListOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a block list used for query suggestions for an index. Updates to a block list might not take effect
        right away. Amazon Kendra needs to refresh the entire suggestions list to apply any updates to the block list.
        Other changes not related to the block list apply immediately. If a block list is updating, then you need to
        wait for the first update to finish before submitting another update. Amazon Kendra supports partial updates, so
        you only need to provide the fields you want to update. UpdateQuerySuggestionsBlockList is currently not
        supported in the Amazon Web Services GovCloud (US-West) region.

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
            await self._with_raw_response.update_query_suggestions_block_list(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncQuerySuggestionsBlockListWithRawResponse:
        return self._with_raw_response


class QuerySuggestionsBlockListWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_query_suggestions_block_list(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateQuerySuggestionsBlockListErrorBody]:
        """Creates a block list to exlcude certain queries from suggestions. Any query that contains words or phrases
        specified in the block list is blocked or filtered out from being shown as a suggestion. You need to provide the
        file location of your block list text file in your S3 bucket. In your text file, enter each block word or phrase
        on a separate line. For information on the current quota limits for block lists, see Quotas for Amazon Kendra.
        CreateQuerySuggestionsBlockList is currently not supported in the Amazon Web Services GovCloud (US-West) region.
        For an example of creating a block list for query suggestions using the Python SDK, see Query suggestions block
        list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateQuerySuggestionsBlockList"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_query_suggestions_block_list_error_mapper,
            request_options=request_options,
        )

    def delete_query_suggestions_block_list(
        self,
        x_amz_target: XAmzTargetDeleteQuerySuggestionsBlockListOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteQuerySuggestionsBlockListErrorBody]:
        """Deletes a block list used for query suggestions for an index. A deleted block list might not take effect
        right away. Amazon Kendra needs to refresh the entire suggestions list to add back the queries that were
        previously blocked. DeleteQuerySuggestionsBlockList is currently not supported in the Amazon Web Services
        GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteQuerySuggestionsBlockList"),
            headers=[
                param[XAmzTargetDeleteQuerySuggestionsBlockListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_query_suggestions_block_list_error_mapper,
            request_options=request_options,
        )

    def describe_query_suggestions_block_list(
        self,
        x_amz_target: XAmzTargetDescribeQuerySuggestionsBlockListOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeQuerySuggestionsBlockListErrorBody]:
        """Gets information about a block list used for query suggestions for an index. This is used to check the
        current settings that are applied to a block list. DescribeQuerySuggestionsBlockList is currently not supported
        in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeQuerySuggestionsBlockList"),
            headers=[
                param[XAmzTargetDescribeQuerySuggestionsBlockListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_query_suggestions_block_list_error_mapper,
            request_options=request_options,
        )

    def list_query_suggestions_block_lists(
        self,
        x_amz_target: XAmzTargetListQuerySuggestionsBlockListsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListQuerySuggestionsBlockListsErrorBody]:
        """Lists the block lists used for query suggestions for an index. For information on the current quota limits
        for block lists, see Quotas for Amazon Kendra. ListQuerySuggestionsBlockLists is currently not supported in the
        Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListQuerySuggestionsBlockLists"),
            headers=[
                param[XAmzTargetListQuerySuggestionsBlockListsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_query_suggestions_block_lists_error_mapper,
            request_options=request_options,
        )

    def update_query_suggestions_block_list(
        self,
        x_amz_target: XAmzTargetUpdateQuerySuggestionsBlockListOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateQuerySuggestionsBlockListErrorBody]:
        """Updates a block list used for query suggestions for an index. Updates to a block list might not take effect
        right away. Amazon Kendra needs to refresh the entire suggestions list to apply any updates to the block list.
        Other changes not related to the block list apply immediately. If a block list is updating, then you need to
        wait for the first update to finish before submitting another update. Amazon Kendra supports partial updates, so
        you only need to provide the fields you want to update. UpdateQuerySuggestionsBlockList is currently not
        supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateQuerySuggestionsBlockList"),
            headers=[
                param[XAmzTargetUpdateQuerySuggestionsBlockListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_query_suggestions_block_list_error_mapper,
            request_options=request_options,
        )


class AsyncQuerySuggestionsBlockListWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_query_suggestions_block_list(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateQuerySuggestionsBlockListErrorBody]:
        """Creates a block list to exlcude certain queries from suggestions. Any query that contains words or phrases
        specified in the block list is blocked or filtered out from being shown as a suggestion. You need to provide the
        file location of your block list text file in your S3 bucket. In your text file, enter each block word or phrase
        on a separate line. For information on the current quota limits for block lists, see Quotas for Amazon Kendra.
        CreateQuerySuggestionsBlockList is currently not supported in the Amazon Web Services GovCloud (US-West) region.
        For an example of creating a block list for query suggestions using the Python SDK, see Query suggestions block
        list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateQuerySuggestionsBlockList"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_query_suggestions_block_list_error_mapper,
            request_options=request_options,
        )

    async def delete_query_suggestions_block_list(
        self,
        x_amz_target: XAmzTargetDeleteQuerySuggestionsBlockListOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteQuerySuggestionsBlockListErrorBody]:
        """Deletes a block list used for query suggestions for an index. A deleted block list might not take effect
        right away. Amazon Kendra needs to refresh the entire suggestions list to add back the queries that were
        previously blocked. DeleteQuerySuggestionsBlockList is currently not supported in the Amazon Web Services
        GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteQuerySuggestionsBlockList"),
            headers=[
                param[XAmzTargetDeleteQuerySuggestionsBlockListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_query_suggestions_block_list_error_mapper,
            request_options=request_options,
        )

    async def describe_query_suggestions_block_list(
        self,
        x_amz_target: XAmzTargetDescribeQuerySuggestionsBlockListOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeQuerySuggestionsBlockListErrorBody]:
        """Gets information about a block list used for query suggestions for an index. This is used to check the
        current settings that are applied to a block list. DescribeQuerySuggestionsBlockList is currently not supported
        in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeQuerySuggestionsBlockList"),
            headers=[
                param[XAmzTargetDescribeQuerySuggestionsBlockListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_query_suggestions_block_list_error_mapper,
            request_options=request_options,
        )

    async def list_query_suggestions_block_lists(
        self,
        x_amz_target: XAmzTargetListQuerySuggestionsBlockListsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListQuerySuggestionsBlockListsErrorBody]:
        """Lists the block lists used for query suggestions for an index. For information on the current quota limits
        for block lists, see Quotas for Amazon Kendra. ListQuerySuggestionsBlockLists is currently not supported in the
        Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListQuerySuggestionsBlockLists"),
            headers=[
                param[XAmzTargetListQuerySuggestionsBlockListsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_query_suggestions_block_lists_error_mapper,
            request_options=request_options,
        )

    async def update_query_suggestions_block_list(
        self,
        x_amz_target: XAmzTargetUpdateQuerySuggestionsBlockListOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateQuerySuggestionsBlockListErrorBody]:
        """Updates a block list used for query suggestions for an index. Updates to a block list might not take effect
        right away. Amazon Kendra needs to refresh the entire suggestions list to apply any updates to the block list.
        Other changes not related to the block list apply immediately. If a block list is updating, then you need to
        wait for the first update to finish before submitting another update. Amazon Kendra supports partial updates, so
        you only need to provide the fields you want to update. UpdateQuerySuggestionsBlockList is currently not
        supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateQuerySuggestionsBlockList"),
            headers=[
                param[XAmzTargetUpdateQuerySuggestionsBlockListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_query_suggestions_block_list_error_mapper,
            request_options=request_options,
        )
