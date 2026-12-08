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
from ..errors.create_rescore_execution_plan_error import (
    CreateRescoreExecutionPlanErrorBody,
    create_rescore_execution_plan_error_mapper,
)
from ..errors.delete_rescore_execution_plan_error import (
    DeleteRescoreExecutionPlanErrorBody,
    delete_rescore_execution_plan_error_mapper,
)
from ..errors.describe_rescore_execution_plan_error import (
    DescribeRescoreExecutionPlanErrorBody,
    describe_rescore_execution_plan_error_mapper,
)
from ..errors.list_rescore_execution_plans_error import (
    ListRescoreExecutionPlansErrorBody,
    list_rescore_execution_plans_error_mapper,
)
from ..errors.update_rescore_execution_plan_error import (
    UpdateRescoreExecutionPlanErrorBody,
    update_rescore_execution_plan_error_mapper,
)
from ..models.enums.x_amz_target_aws_kendra_frontend_service_rescore_execution_plan_api import (
    XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApiOrStr,
)
from ..models.enums.x_amz_target_delete_rescore_execution_plan import XAmzTargetDeleteRescoreExecutionPlanOrStr
from ..models.enums.x_amz_target_describe_rescore_execution_plan import XAmzTargetDescribeRescoreExecutionPlanOrStr
from ..models.enums.x_amz_target_list_rescore_execution_plans import XAmzTargetListRescoreExecutionPlansOrStr
from ..models.enums.x_amz_target_update_rescore_execution_plan import XAmzTargetUpdateRescoreExecutionPlanOrStr
from ..server.server import Server


class RescoreExecutionPlan:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RescoreExecutionPlanWithRawResponse(client, server, auth)

    def create_rescore_execution_plan(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource
        used for provisioning the Rescore API. You set the number of capacity units that you require for Amazon Kendra
        Intelligent Ranking to rescore or re-rank a search service's results. For an example of using the
        CreateRescoreExecutionPlan API, including using the Python and Java SDKs, see Semantically ranking a search
        service's results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_rescore_execution_plan(x_amz_target, request_options=request_options)
        )

    def delete_rescore_execution_plan(
        self,
        x_amz_target: XAmzTargetDeleteRescoreExecutionPlanOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource
        used for provisioning the Rescore API.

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
            self._with_raw_response.delete_rescore_execution_plan(x_amz_target, request_options=request_options)
        )

    def describe_rescore_execution_plan(
        self,
        x_amz_target: XAmzTargetDescribeRescoreExecutionPlanOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent
        Ranking resource used for provisioning the Rescore API.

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
            self._with_raw_response.describe_rescore_execution_plan(x_amz_target, request_options=request_options)
        )

    def list_rescore_execution_plans(
        self,
        x_amz_target: XAmzTargetListRescoreExecutionPlansOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists your rescore execution plans. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource
        used for provisioning the Rescore API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_rescore_execution_plans(x_amz_target, request_options=request_options)
        )

    def update_rescore_execution_plan(
        self,
        x_amz_target: XAmzTargetUpdateRescoreExecutionPlanOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource
        used for provisioning the Rescore API. You can update the number of capacity units you require for Amazon Kendra
        Intelligent Ranking to rescore or re-rank a search service's results.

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
            self._with_raw_response.update_rescore_execution_plan(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> RescoreExecutionPlanWithRawResponse:
        return self._with_raw_response


class AsyncRescoreExecutionPlan:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRescoreExecutionPlanWithRawResponse(client, server, auth)

    async def create_rescore_execution_plan(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource
        used for provisioning the Rescore API. You set the number of capacity units that you require for Amazon Kendra
        Intelligent Ranking to rescore or re-rank a search service's results. For an example of using the
        CreateRescoreExecutionPlan API, including using the Python and Java SDKs, see Semantically ranking a search
        service's results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_rescore_execution_plan(x_amz_target, request_options=request_options)
        )

    async def delete_rescore_execution_plan(
        self,
        x_amz_target: XAmzTargetDeleteRescoreExecutionPlanOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource
        used for provisioning the Rescore API.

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
            await self._with_raw_response.delete_rescore_execution_plan(x_amz_target, request_options=request_options)
        )

    async def describe_rescore_execution_plan(
        self,
        x_amz_target: XAmzTargetDescribeRescoreExecutionPlanOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent
        Ranking resource used for provisioning the Rescore API.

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
            await self._with_raw_response.describe_rescore_execution_plan(x_amz_target, request_options=request_options)
        )

    async def list_rescore_execution_plans(
        self,
        x_amz_target: XAmzTargetListRescoreExecutionPlansOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists your rescore execution plans. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource
        used for provisioning the Rescore API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_rescore_execution_plans(x_amz_target, request_options=request_options)
        )

    async def update_rescore_execution_plan(
        self,
        x_amz_target: XAmzTargetUpdateRescoreExecutionPlanOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource
        used for provisioning the Rescore API. You can update the number of capacity units you require for Amazon Kendra
        Intelligent Ranking to rescore or re-rank a search service's results.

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
            await self._with_raw_response.update_rescore_execution_plan(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRescoreExecutionPlanWithRawResponse:
        return self._with_raw_response


class RescoreExecutionPlanWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_rescore_execution_plan(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRescoreExecutionPlanErrorBody]:
        """Creates a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource
        used for provisioning the Rescore API. You set the number of capacity units that you require for Amazon Kendra
        Intelligent Ranking to rescore or re-rank a search service's results. For an example of using the
        CreateRescoreExecutionPlan API, including using the Python and Java SDKs, see Semantically ranking a search
        service's results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateRescoreExecutionPlan"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_rescore_execution_plan_error_mapper,
            request_options=request_options,
        )

    def delete_rescore_execution_plan(
        self,
        x_amz_target: XAmzTargetDeleteRescoreExecutionPlanOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRescoreExecutionPlanErrorBody]:
        """Deletes a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource
        used for provisioning the Rescore API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteRescoreExecutionPlan"),
            headers=[
                param[XAmzTargetDeleteRescoreExecutionPlanOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_rescore_execution_plan_error_mapper,
            request_options=request_options,
        )

    def describe_rescore_execution_plan(
        self,
        x_amz_target: XAmzTargetDescribeRescoreExecutionPlanOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRescoreExecutionPlanErrorBody]:
        """Gets information about a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent
        Ranking resource used for provisioning the Rescore API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeRescoreExecutionPlan"),
            headers=[
                param[XAmzTargetDescribeRescoreExecutionPlanOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_rescore_execution_plan_error_mapper,
            request_options=request_options,
        )

    def list_rescore_execution_plans(
        self,
        x_amz_target: XAmzTargetListRescoreExecutionPlansOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRescoreExecutionPlansErrorBody]:
        """Lists your rescore execution plans. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource
        used for provisioning the Rescore API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListRescoreExecutionPlans"),
            headers=[
                param[XAmzTargetListRescoreExecutionPlansOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_rescore_execution_plans_error_mapper,
            request_options=request_options,
        )

    def update_rescore_execution_plan(
        self,
        x_amz_target: XAmzTargetUpdateRescoreExecutionPlanOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRescoreExecutionPlanErrorBody]:
        """Updates a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource
        used for provisioning the Rescore API. You can update the number of capacity units you require for Amazon Kendra
        Intelligent Ranking to rescore or re-rank a search service's results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateRescoreExecutionPlan"),
            headers=[
                param[XAmzTargetUpdateRescoreExecutionPlanOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_rescore_execution_plan_error_mapper,
            request_options=request_options,
        )


class AsyncRescoreExecutionPlanWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_rescore_execution_plan(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRescoreExecutionPlanErrorBody]:
        """Creates a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource
        used for provisioning the Rescore API. You set the number of capacity units that you require for Amazon Kendra
        Intelligent Ranking to rescore or re-rank a search service's results. For an example of using the
        CreateRescoreExecutionPlan API, including using the Python and Java SDKs, see Semantically ranking a search
        service's results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateRescoreExecutionPlan"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_rescore_execution_plan_error_mapper,
            request_options=request_options,
        )

    async def delete_rescore_execution_plan(
        self,
        x_amz_target: XAmzTargetDeleteRescoreExecutionPlanOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRescoreExecutionPlanErrorBody]:
        """Deletes a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource
        used for provisioning the Rescore API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteRescoreExecutionPlan"),
            headers=[
                param[XAmzTargetDeleteRescoreExecutionPlanOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_rescore_execution_plan_error_mapper,
            request_options=request_options,
        )

    async def describe_rescore_execution_plan(
        self,
        x_amz_target: XAmzTargetDescribeRescoreExecutionPlanOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRescoreExecutionPlanErrorBody]:
        """Gets information about a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent
        Ranking resource used for provisioning the Rescore API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeRescoreExecutionPlan"),
            headers=[
                param[XAmzTargetDescribeRescoreExecutionPlanOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_rescore_execution_plan_error_mapper,
            request_options=request_options,
        )

    async def list_rescore_execution_plans(
        self,
        x_amz_target: XAmzTargetListRescoreExecutionPlansOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRescoreExecutionPlansErrorBody]:
        """Lists your rescore execution plans. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource
        used for provisioning the Rescore API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListRescoreExecutionPlans"),
            headers=[
                param[XAmzTargetListRescoreExecutionPlansOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_rescore_execution_plans_error_mapper,
            request_options=request_options,
        )

    async def update_rescore_execution_plan(
        self,
        x_amz_target: XAmzTargetUpdateRescoreExecutionPlanOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRescoreExecutionPlanErrorBody]:
        """Updates a rescore execution plan. A rescore execution plan is an Amazon Kendra Intelligent Ranking resource
        used for provisioning the Rescore API. You can update the number of capacity units you require for Amazon Kendra
        Intelligent Ranking to rescore or re-rank a search service's results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateRescoreExecutionPlan"),
            headers=[
                param[XAmzTargetUpdateRescoreExecutionPlanOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_rescore_execution_plan_error_mapper,
            request_options=request_options,
        )
