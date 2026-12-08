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
from ..errors.create_access_control_configuration_error import (
    CreateAccessControlConfigurationErrorBody,
    create_access_control_configuration_error_mapper,
)
from ..errors.delete_access_control_configuration_error import (
    DeleteAccessControlConfigurationErrorBody,
    delete_access_control_configuration_error_mapper,
)
from ..errors.describe_access_control_configuration_error import (
    DescribeAccessControlConfigurationErrorBody,
    describe_access_control_configuration_error_mapper,
)
from ..errors.list_access_control_configurations_error import (
    ListAccessControlConfigurationsErrorBody,
    list_access_control_configurations_error_mapper,
)
from ..errors.update_access_control_configuration_error import (
    UpdateAccessControlConfigurationErrorBody,
    update_access_control_configuration_error_mapper,
)
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_delete_access_control_configuration import (
    XAmzTargetDeleteAccessControlConfigurationOrStr,
)
from ..models.enums.x_amz_target_describe_access_control_configuration import (
    XAmzTargetDescribeAccessControlConfigurationOrStr,
)
from ..models.enums.x_amz_target_list_access_control_configurations import (
    XAmzTargetListAccessControlConfigurationsOrStr,
)
from ..models.enums.x_amz_target_update_access_control_configuration import (
    XAmzTargetUpdateAccessControlConfigurationOrStr,
)
from ..server.server import Server


class AccessControlConfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccessControlConfigurationWithRawResponse(client, server, auth)

    def create_access_control_configuration(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an access configuration for your documents. This includes user and group access information for your
        documents. This is useful for user context filtering, where search results are filtered based on the user or
        their group access to documents. You can use this to re-configure your existing document level access control
        without indexing all of your documents again. For example, your index contains top-secret company documents that
        only certain employees or users should access. One of these users leaves the company or switches to a team that
        should be blocked from accessing top-secret documents. The user still has access to top-secret documents because
        the user had access when your documents were previously indexed. You can create a specific access control
        configuration for the user with deny access. You can later update the access control configuration to allow
        access if the user returns to the company and re-joins the 'top-secret' team. You can re-configure access
        control for your documents as circumstances change. To apply your access control configuration to certain
        documents, you call the BatchPutDocument API with the AccessControlConfigurationId included in the Document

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
            self._with_raw_response.create_access_control_configuration(x_amz_target, request_options=request_options)
        )

    def delete_access_control_configuration(
        self,
        x_amz_target: XAmzTargetDeleteAccessControlConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an access control configuration that you created for your documents in an index. This includes user
        and group access information for your documents. This is useful for user context filtering, where search results
        are filtered based on the user or their group access to documents.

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
            self._with_raw_response.delete_access_control_configuration(x_amz_target, request_options=request_options)
        )

    def describe_access_control_configuration(
        self,
        x_amz_target: XAmzTargetDescribeAccessControlConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about an access control configuration that you created for your documents in an index. This
        includes user and group access information for your documents. This is useful for user context filtering, where
        search results are filtered based on the user or their group access to documents.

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
            self._with_raw_response.describe_access_control_configuration(x_amz_target, request_options=request_options)
        )

    def list_access_control_configurations(
        self,
        x_amz_target: XAmzTargetListAccessControlConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists one or more access control configurations for an index. This includes user and group access information
        for your documents. This is useful for user context filtering, where search results are filtered based on the
        user or their group access to documents.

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
            self._with_raw_response.list_access_control_configurations(x_amz_target, request_options=request_options)
        )

    def update_access_control_configuration(
        self,
        x_amz_target: XAmzTargetUpdateAccessControlConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an access control configuration for your documents in an index. This includes user and group access
        information for your documents. This is useful for user context filtering, where search results are filtered
        based on the user or their group access to documents. You can update an access control configuration you created
        without indexing all of your documents again. For example, your index contains top-secret company documents that
        only certain employees or users should access. You created an 'allow' access control configuration for one user
        who recently joined the 'top-secret' team, switching from a team with 'deny' access to top-secret documents.
        However, the user suddenly returns to their previous team and should no longer have access to top secret
        documents. You can update the access control configuration to re-configure access control for your documents as
        circumstances change. You call the BatchPutDocument API to apply the updated access control configuration, with
        the AccessControlConfigurationId included in the Document object. If you use an S3 bucket as a data source, you
        synchronize your data source to apply the AccessControlConfigurationId in the .metadata.json fi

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
            self._with_raw_response.update_access_control_configuration(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AccessControlConfigurationWithRawResponse:
        return self._with_raw_response


class AsyncAccessControlConfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccessControlConfigurationWithRawResponse(client, server, auth)

    async def create_access_control_configuration(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates an access configuration for your documents. This includes user and group access information for your
        documents. This is useful for user context filtering, where search results are filtered based on the user or
        their group access to documents. You can use this to re-configure your existing document level access control
        without indexing all of your documents again. For example, your index contains top-secret company documents that
        only certain employees or users should access. One of these users leaves the company or switches to a team that
        should be blocked from accessing top-secret documents. The user still has access to top-secret documents because
        the user had access when your documents were previously indexed. You can create a specific access control
        configuration for the user with deny access. You can later update the access control configuration to allow
        access if the user returns to the company and re-joins the 'top-secret' team. You can re-configure access
        control for your documents as circumstances change. To apply your access control configuration to certain
        documents, you call the BatchPutDocument API with the AccessControlConfigurationId included in the Document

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
            await self._with_raw_response.create_access_control_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_access_control_configuration(
        self,
        x_amz_target: XAmzTargetDeleteAccessControlConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an access control configuration that you created for your documents in an index. This includes user
        and group access information for your documents. This is useful for user context filtering, where search results
        are filtered based on the user or their group access to documents.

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
            await self._with_raw_response.delete_access_control_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_access_control_configuration(
        self,
        x_amz_target: XAmzTargetDescribeAccessControlConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about an access control configuration that you created for your documents in an index. This
        includes user and group access information for your documents. This is useful for user context filtering, where
        search results are filtered based on the user or their group access to documents.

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
            await self._with_raw_response.describe_access_control_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_access_control_configurations(
        self,
        x_amz_target: XAmzTargetListAccessControlConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists one or more access control configurations for an index. This includes user and group access information
        for your documents. This is useful for user context filtering, where search results are filtered based on the
        user or their group access to documents.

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
            await self._with_raw_response.list_access_control_configurations(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_access_control_configuration(
        self,
        x_amz_target: XAmzTargetUpdateAccessControlConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an access control configuration for your documents in an index. This includes user and group access
        information for your documents. This is useful for user context filtering, where search results are filtered
        based on the user or their group access to documents. You can update an access control configuration you created
        without indexing all of your documents again. For example, your index contains top-secret company documents that
        only certain employees or users should access. You created an 'allow' access control configuration for one user
        who recently joined the 'top-secret' team, switching from a team with 'deny' access to top-secret documents.
        However, the user suddenly returns to their previous team and should no longer have access to top secret
        documents. You can update the access control configuration to re-configure access control for your documents as
        circumstances change. You call the BatchPutDocument API to apply the updated access control configuration, with
        the AccessControlConfigurationId included in the Document object. If you use an S3 bucket as a data source, you
        synchronize your data source to apply the AccessControlConfigurationId in the .metadata.json fi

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
            await self._with_raw_response.update_access_control_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAccessControlConfigurationWithRawResponse:
        return self._with_raw_response


class AccessControlConfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_access_control_configuration(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateAccessControlConfigurationErrorBody]:
        """Creates an access configuration for your documents. This includes user and group access information for your
        documents. This is useful for user context filtering, where search results are filtered based on the user or
        their group access to documents. You can use this to re-configure your existing document level access control
        without indexing all of your documents again. For example, your index contains top-secret company documents that
        only certain employees or users should access. One of these users leaves the company or switches to a team that
        should be blocked from accessing top-secret documents. The user still has access to top-secret documents because
        the user had access when your documents were previously indexed. You can create a specific access control
        configuration for the user with deny access. You can later update the access control configuration to allow
        access if the user returns to the company and re-joins the 'top-secret' team. You can re-configure access
        control for your documents as circumstances change. To apply your access control configuration to certain
        documents, you call the BatchPutDocument API with the AccessControlConfigurationId included in the Document

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAccessControlConfiguration"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_access_control_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_access_control_configuration(
        self,
        x_amz_target: XAmzTargetDeleteAccessControlConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccessControlConfigurationErrorBody]:
        """Deletes an access control configuration that you created for your documents in an index. This includes user
        and group access information for your documents. This is useful for user context filtering, where search results
        are filtered based on the user or their group access to documents.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAccessControlConfiguration"),
            headers=[
                param[XAmzTargetDeleteAccessControlConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_access_control_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_access_control_configuration(
        self,
        x_amz_target: XAmzTargetDescribeAccessControlConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAccessControlConfigurationErrorBody]:
        """Gets information about an access control configuration that you created for your documents in an index. This
        includes user and group access information for your documents. This is useful for user context filtering, where
        search results are filtered based on the user or their group access to documents.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAccessControlConfiguration"),
            headers=[
                param[XAmzTargetDescribeAccessControlConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_access_control_configuration_error_mapper,
            request_options=request_options,
        )

    def list_access_control_configurations(
        self,
        x_amz_target: XAmzTargetListAccessControlConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccessControlConfigurationsErrorBody]:
        """Lists one or more access control configurations for an index. This includes user and group access information
        for your documents. This is useful for user context filtering, where search results are filtered based on the
        user or their group access to documents.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccessControlConfigurations"),
            headers=[
                param[XAmzTargetListAccessControlConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_access_control_configurations_error_mapper,
            request_options=request_options,
        )

    def update_access_control_configuration(
        self,
        x_amz_target: XAmzTargetUpdateAccessControlConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAccessControlConfigurationErrorBody]:
        """Updates an access control configuration for your documents in an index. This includes user and group access
        information for your documents. This is useful for user context filtering, where search results are filtered
        based on the user or their group access to documents. You can update an access control configuration you created
        without indexing all of your documents again. For example, your index contains top-secret company documents that
        only certain employees or users should access. You created an 'allow' access control configuration for one user
        who recently joined the 'top-secret' team, switching from a team with 'deny' access to top-secret documents.
        However, the user suddenly returns to their previous team and should no longer have access to top secret
        documents. You can update the access control configuration to re-configure access control for your documents as
        circumstances change. You call the BatchPutDocument API to apply the updated access control configuration, with
        the AccessControlConfigurationId included in the Document object. If you use an S3 bucket as a data source, you
        synchronize your data source to apply the AccessControlConfigurationId in the .metadata.json fi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAccessControlConfiguration"),
            headers=[
                param[XAmzTargetUpdateAccessControlConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_access_control_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncAccessControlConfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_access_control_configuration(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateAccessControlConfigurationErrorBody]:
        """Creates an access configuration for your documents. This includes user and group access information for your
        documents. This is useful for user context filtering, where search results are filtered based on the user or
        their group access to documents. You can use this to re-configure your existing document level access control
        without indexing all of your documents again. For example, your index contains top-secret company documents that
        only certain employees or users should access. One of these users leaves the company or switches to a team that
        should be blocked from accessing top-secret documents. The user still has access to top-secret documents because
        the user had access when your documents were previously indexed. You can create a specific access control
        configuration for the user with deny access. You can later update the access control configuration to allow
        access if the user returns to the company and re-joins the 'top-secret' team. You can re-configure access
        control for your documents as circumstances change. To apply your access control configuration to certain
        documents, you call the BatchPutDocument API with the AccessControlConfigurationId included in the Document

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAccessControlConfiguration"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_access_control_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_access_control_configuration(
        self,
        x_amz_target: XAmzTargetDeleteAccessControlConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccessControlConfigurationErrorBody]:
        """Deletes an access control configuration that you created for your documents in an index. This includes user
        and group access information for your documents. This is useful for user context filtering, where search results
        are filtered based on the user or their group access to documents.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAccessControlConfiguration"),
            headers=[
                param[XAmzTargetDeleteAccessControlConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_access_control_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_access_control_configuration(
        self,
        x_amz_target: XAmzTargetDescribeAccessControlConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAccessControlConfigurationErrorBody]:
        """Gets information about an access control configuration that you created for your documents in an index. This
        includes user and group access information for your documents. This is useful for user context filtering, where
        search results are filtered based on the user or their group access to documents.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAccessControlConfiguration"),
            headers=[
                param[XAmzTargetDescribeAccessControlConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_access_control_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_access_control_configurations(
        self,
        x_amz_target: XAmzTargetListAccessControlConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccessControlConfigurationsErrorBody]:
        """Lists one or more access control configurations for an index. This includes user and group access information
        for your documents. This is useful for user context filtering, where search results are filtered based on the
        user or their group access to documents.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccessControlConfigurations"),
            headers=[
                param[XAmzTargetListAccessControlConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_access_control_configurations_error_mapper,
            request_options=request_options,
        )

    async def update_access_control_configuration(
        self,
        x_amz_target: XAmzTargetUpdateAccessControlConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAccessControlConfigurationErrorBody]:
        """Updates an access control configuration for your documents in an index. This includes user and group access
        information for your documents. This is useful for user context filtering, where search results are filtered
        based on the user or their group access to documents. You can update an access control configuration you created
        without indexing all of your documents again. For example, your index contains top-secret company documents that
        only certain employees or users should access. You created an 'allow' access control configuration for one user
        who recently joined the 'top-secret' team, switching from a team with 'deny' access to top-secret documents.
        However, the user suddenly returns to their previous team and should no longer have access to top secret
        documents. You can update the access control configuration to re-configure access control for your documents as
        circumstances change. You call the BatchPutDocument API to apply the updated access control configuration, with
        the AccessControlConfigurationId included in the Document object. If you use an S3 bucket as a data source, you
        synchronize your data source to apply the AccessControlConfigurationId in the .metadata.json fi

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAccessControlConfiguration"),
            headers=[
                param[XAmzTargetUpdateAccessControlConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_access_control_configuration_error_mapper,
            request_options=request_options,
        )
