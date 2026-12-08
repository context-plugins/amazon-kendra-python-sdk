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
from ..errors.delete_principal_mapping_error import (
    DeletePrincipalMappingErrorBody,
    delete_principal_mapping_error_mapper,
)
from ..errors.describe_principal_mapping_error import (
    DescribePrincipalMappingErrorBody,
    describe_principal_mapping_error_mapper,
)
from ..errors.put_principal_mapping_error import PutPrincipalMappingErrorBody, put_principal_mapping_error_mapper
from ..models.enums.x_amz_target_aws_kendra_frontend_service_principal_mapping_api import (
    XAmzTargetAwsKendraFrontendServicePrincipalMappingApiOrStr,
)
from ..models.enums.x_amz_target_describe_principal_mapping import XAmzTargetDescribePrincipalMappingOrStr
from ..models.enums.x_amz_target_put_principal_mapping import XAmzTargetPutPrincipalMappingOrStr
from ..server.server import Server


class PrincipalMapping:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PrincipalMappingWithRawResponse(client, server, auth)

    def delete_principal_mapping(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServicePrincipalMappingApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a group so that all users that belong to the group can no longer access documents only available to
        that group. For example, after deleting the group "Summer Interns", all interns who belonged to that group no
        longer see intern-only documents in their search results. If you want to delete or replace users or sub groups
        of a group, you need to use the PutPrincipalMapping operation. For example, if a user in the group "Engineering"
        leaves the engineering team and another user takes their place, you provide an updated list of users or sub
        groups that belong to the "Engineering" group when calling PutPrincipalMapping. You can update your internal
        list of users or sub groups and input this list when calling PutPrincipalMapping. DeletePrincipalMapping is
        currently not supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_principal_mapping(x_amz_target, request_options=request_options))

    def describe_principal_mapping(
        self,
        x_amz_target: XAmzTargetDescribePrincipalMappingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the processing of PUT and DELETE actions for mapping users to their groups. This includes
        information on the status of actions currently processing or yet to be processed, when actions were last
        updated, when actions were received by Amazon Kendra, the latest action that should process and apply after
        other actions, and useful error messages if an action could not be processed. DescribePrincipalMapping is
        currently not supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_principal_mapping(x_amz_target, request_options=request_options))

    def put_principal_mapping(
        self, x_amz_target: XAmzTargetPutPrincipalMappingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Maps users to their groups so that you only need to provide the user ID when you issue the query. You can
        also map sub groups to groups. For example, the group "Company Intellectual Property Teams" includes sub groups
        "Research" and "Engineering". These sub groups include their own list of users or people who work in these
        teams. Only users who work in research and engineering, and therefore belong in the intellectual property group,
        can see top-secret company documents in their search results. This is useful for user context filtering, where
        search results are filtered based on the user or their group access to documents. For more information, see
        Filtering on user context. If more than five PUT actions for a group are currently processing, a validation
        exception is thrown.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_principal_mapping(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> PrincipalMappingWithRawResponse:
        return self._with_raw_response


class AsyncPrincipalMapping:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPrincipalMappingWithRawResponse(client, server, auth)

    async def delete_principal_mapping(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServicePrincipalMappingApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a group so that all users that belong to the group can no longer access documents only available to
        that group. For example, after deleting the group "Summer Interns", all interns who belonged to that group no
        longer see intern-only documents in their search results. If you want to delete or replace users or sub groups
        of a group, you need to use the PutPrincipalMapping operation. For example, if a user in the group "Engineering"
        leaves the engineering team and another user takes their place, you provide an updated list of users or sub
        groups that belong to the "Engineering" group when calling PutPrincipalMapping. You can update your internal
        list of users or sub groups and input this list when calling PutPrincipalMapping. DeletePrincipalMapping is
        currently not supported in the Amazon Web Services GovCloud (US-West) region.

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
            await self._with_raw_response.delete_principal_mapping(x_amz_target, request_options=request_options)
        )

    async def describe_principal_mapping(
        self,
        x_amz_target: XAmzTargetDescribePrincipalMappingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the processing of PUT and DELETE actions for mapping users to their groups. This includes
        information on the status of actions currently processing or yet to be processed, when actions were last
        updated, when actions were received by Amazon Kendra, the latest action that should process and apply after
        other actions, and useful error messages if an action could not be processed. DescribePrincipalMapping is
        currently not supported in the Amazon Web Services GovCloud (US-West) region.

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
            await self._with_raw_response.describe_principal_mapping(x_amz_target, request_options=request_options)
        )

    async def put_principal_mapping(
        self,
        x_amz_target: XAmzTargetPutPrincipalMappingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Maps users to their groups so that you only need to provide the user ID when you issue the query. You can
        also map sub groups to groups. For example, the group "Company Intellectual Property Teams" includes sub groups
        "Research" and "Engineering". These sub groups include their own list of users or people who work in these
        teams. Only users who work in research and engineering, and therefore belong in the intellectual property group,
        can see top-secret company documents in their search results. This is useful for user context filtering, where
        search results are filtered based on the user or their group access to documents. For more information, see
        Filtering on user context. If more than five PUT actions for a group are currently processing, a validation
        exception is thrown.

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
            await self._with_raw_response.put_principal_mapping(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPrincipalMappingWithRawResponse:
        return self._with_raw_response


class PrincipalMappingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_principal_mapping(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServicePrincipalMappingApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePrincipalMappingErrorBody]:
        """Deletes a group so that all users that belong to the group can no longer access documents only available to
        that group. For example, after deleting the group "Summer Interns", all interns who belonged to that group no
        longer see intern-only documents in their search results. If you want to delete or replace users or sub groups
        of a group, you need to use the PutPrincipalMapping operation. For example, if a user in the group "Engineering"
        leaves the engineering team and another user takes their place, you provide an updated list of users or sub
        groups that belong to the "Engineering" group when calling PutPrincipalMapping. You can update your internal
        list of users or sub groups and input this list when calling PutPrincipalMapping. DeletePrincipalMapping is
        currently not supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePrincipalMapping"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServicePrincipalMappingApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_principal_mapping_error_mapper,
            request_options=request_options,
        )

    def describe_principal_mapping(
        self,
        x_amz_target: XAmzTargetDescribePrincipalMappingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePrincipalMappingErrorBody]:
        """Describes the processing of PUT and DELETE actions for mapping users to their groups. This includes
        information on the status of actions currently processing or yet to be processed, when actions were last
        updated, when actions were received by Amazon Kendra, the latest action that should process and apply after
        other actions, and useful error messages if an action could not be processed. DescribePrincipalMapping is
        currently not supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePrincipalMapping"),
            headers=[
                param[XAmzTargetDescribePrincipalMappingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_principal_mapping_error_mapper,
            request_options=request_options,
        )

    def put_principal_mapping(
        self, x_amz_target: XAmzTargetPutPrincipalMappingOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutPrincipalMappingErrorBody]:
        """Maps users to their groups so that you only need to provide the user ID when you issue the query. You can
        also map sub groups to groups. For example, the group "Company Intellectual Property Teams" includes sub groups
        "Research" and "Engineering". These sub groups include their own list of users or people who work in these
        teams. Only users who work in research and engineering, and therefore belong in the intellectual property group,
        can see top-secret company documents in their search results. This is useful for user context filtering, where
        search results are filtered based on the user or their group access to documents. For more information, see
        Filtering on user context. If more than five PUT actions for a group are currently processing, a validation
        exception is thrown.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutPrincipalMapping"),
            headers=[
                param[XAmzTargetPutPrincipalMappingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_principal_mapping_error_mapper,
            request_options=request_options,
        )


class AsyncPrincipalMappingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_principal_mapping(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServicePrincipalMappingApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePrincipalMappingErrorBody]:
        """Deletes a group so that all users that belong to the group can no longer access documents only available to
        that group. For example, after deleting the group "Summer Interns", all interns who belonged to that group no
        longer see intern-only documents in their search results. If you want to delete or replace users or sub groups
        of a group, you need to use the PutPrincipalMapping operation. For example, if a user in the group "Engineering"
        leaves the engineering team and another user takes their place, you provide an updated list of users or sub
        groups that belong to the "Engineering" group when calling PutPrincipalMapping. You can update your internal
        list of users or sub groups and input this list when calling PutPrincipalMapping. DeletePrincipalMapping is
        currently not supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePrincipalMapping"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServicePrincipalMappingApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_principal_mapping_error_mapper,
            request_options=request_options,
        )

    async def describe_principal_mapping(
        self,
        x_amz_target: XAmzTargetDescribePrincipalMappingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePrincipalMappingErrorBody]:
        """Describes the processing of PUT and DELETE actions for mapping users to their groups. This includes
        information on the status of actions currently processing or yet to be processed, when actions were last
        updated, when actions were received by Amazon Kendra, the latest action that should process and apply after
        other actions, and useful error messages if an action could not be processed. DescribePrincipalMapping is
        currently not supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePrincipalMapping"),
            headers=[
                param[XAmzTargetDescribePrincipalMappingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_principal_mapping_error_mapper,
            request_options=request_options,
        )

    async def put_principal_mapping(
        self,
        x_amz_target: XAmzTargetPutPrincipalMappingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutPrincipalMappingErrorBody]:
        """Maps users to their groups so that you only need to provide the user ID when you issue the query. You can
        also map sub groups to groups. For example, the group "Company Intellectual Property Teams" includes sub groups
        "Research" and "Engineering". These sub groups include their own list of users or people who work in these
        teams. Only users who work in research and engineering, and therefore belong in the intellectual property group,
        can see top-secret company documents in their search results. This is useful for user context filtering, where
        search results are filtered based on the user or their group access to documents. For more information, see
        Filtering on user context. If more than five PUT actions for a group are currently processing, a validation
        exception is thrown.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutPrincipalMapping"),
            headers=[
                param[XAmzTargetPutPrincipalMappingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_principal_mapping_error_mapper,
            request_options=request_options,
        )
