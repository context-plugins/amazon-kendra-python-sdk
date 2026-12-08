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
from ..errors.create_faq_error import CreateFaqErrorBody, create_faq_error_mapper
from ..errors.delete_faq_error import DeleteFaqErrorBody, delete_faq_error_mapper
from ..errors.describe_faq_error import DescribeFaqErrorBody, describe_faq_error_mapper
from ..errors.list_faqs_error import ListFaqsErrorBody, list_faqs_error_mapper
from ..models.enums.x_amz_target_aws_kendra_frontend_service_faqs_api import (
    XAmzTargetAwsKendraFrontendServiceFaqsApiOrStr,
)
from ..models.enums.x_amz_target_delete_faq import XAmzTargetDeleteFaqOrStr
from ..models.enums.x_amz_target_describe_faq import XAmzTargetDescribeFaqOrStr
from ..models.enums.x_amz_target_list_faqs import XAmzTargetListFaqsOrStr
from ..server.server import Server


class Faqs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FaqsWithRawResponse(client, server, auth)

    def create_faq(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceFaqsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a set of frequently ask questions (FAQs) using a specified FAQ file stored in an Amazon S3 bucket.
        Adding FAQs to an index is an asynchronous operation. For an example of adding an FAQ to an index using Python
        and Java SDKs, see Using your FAQ file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_faq(x_amz_target, request_options=request_options))

    def delete_faq(
        self, x_amz_target: XAmzTargetDeleteFaqOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes a FAQ from an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_faq(x_amz_target, request_options=request_options))

    def describe_faq(
        self, x_amz_target: XAmzTargetDescribeFaqOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a FAQ.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_faq(x_amz_target, request_options=request_options))

    def list_faqs(
        self, x_amz_target: XAmzTargetListFaqsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a list of FAQs associated with an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_faqs(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> FaqsWithRawResponse:
        return self._with_raw_response


class AsyncFaqs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFaqsWithRawResponse(client, server, auth)

    async def create_faq(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceFaqsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a set of frequently ask questions (FAQs) using a specified FAQ file stored in an Amazon S3 bucket.
        Adding FAQs to an index is an asynchronous operation. For an example of adding an FAQ to an index using Python
        and Java SDKs, see Using your FAQ file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_faq(x_amz_target, request_options=request_options))

    async def delete_faq(
        self, x_amz_target: XAmzTargetDeleteFaqOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes a FAQ from an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_faq(x_amz_target, request_options=request_options))

    async def describe_faq(
        self, x_amz_target: XAmzTargetDescribeFaqOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a FAQ.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_faq(x_amz_target, request_options=request_options))

    async def list_faqs(
        self, x_amz_target: XAmzTargetListFaqsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets a list of FAQs associated with an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_faqs(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFaqsWithRawResponse:
        return self._with_raw_response


class FaqsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_faq(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceFaqsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateFaqErrorBody]:
        """Creates a set of frequently ask questions (FAQs) using a specified FAQ file stored in an Amazon S3 bucket.
        Adding FAQs to an index is an asynchronous operation. For an example of adding an FAQ to an index using Python
        and Java SDKs, see Using your FAQ file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateFaq"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceFaqsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_faq_error_mapper,
            request_options=request_options,
        )

    def delete_faq(
        self, x_amz_target: XAmzTargetDeleteFaqOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteFaqErrorBody]:
        """Removes a FAQ from an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteFaq"),
            headers=[
                param[XAmzTargetDeleteFaqOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_faq_error_mapper,
            request_options=request_options,
        )

    def describe_faq(
        self, x_amz_target: XAmzTargetDescribeFaqOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeFaqErrorBody]:
        """Gets information about a FAQ.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFaq"),
            headers=[
                param[XAmzTargetDescribeFaqOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_faq_error_mapper,
            request_options=request_options,
        )

    def list_faqs(
        self, x_amz_target: XAmzTargetListFaqsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListFaqsErrorBody]:
        """Gets a list of FAQs associated with an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFaqs"),
            headers=[
                param[XAmzTargetListFaqsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_faqs_error_mapper,
            request_options=request_options,
        )


class AsyncFaqsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_faq(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceFaqsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateFaqErrorBody]:
        """Creates a set of frequently ask questions (FAQs) using a specified FAQ file stored in an Amazon S3 bucket.
        Adding FAQs to an index is an asynchronous operation. For an example of adding an FAQ to an index using Python
        and Java SDKs, see Using your FAQ file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateFaq"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceFaqsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_faq_error_mapper,
            request_options=request_options,
        )

    async def delete_faq(
        self, x_amz_target: XAmzTargetDeleteFaqOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteFaqErrorBody]:
        """Removes a FAQ from an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteFaq"),
            headers=[
                param[XAmzTargetDeleteFaqOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_faq_error_mapper,
            request_options=request_options,
        )

    async def describe_faq(
        self, x_amz_target: XAmzTargetDescribeFaqOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeFaqErrorBody]:
        """Gets information about a FAQ.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeFaq"),
            headers=[
                param[XAmzTargetDescribeFaqOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_faq_error_mapper,
            request_options=request_options,
        )

    async def list_faqs(
        self, x_amz_target: XAmzTargetListFaqsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListFaqsErrorBody]:
        """Gets a list of FAQs associated with an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFaqs"),
            headers=[
                param[XAmzTargetListFaqsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_faqs_error_mapper,
            request_options=request_options,
        )
