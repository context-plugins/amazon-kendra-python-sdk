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
from ..errors.batch_delete_document_error import BatchDeleteDocumentErrorBody, batch_delete_document_error_mapper
from ..errors.batch_get_document_status_error import (
    BatchGetDocumentStatusErrorBody,
    batch_get_document_status_error_mapper,
)
from ..errors.batch_put_document_error import BatchPutDocumentErrorBody, batch_put_document_error_mapper
from ..models.enums.x_amz_target_aws_kendra_frontend_service_documents_api import (
    XAmzTargetAwsKendraFrontendServiceDocumentsApiOrStr,
)
from ..models.enums.x_amz_target_batch_get_document_status import XAmzTargetBatchGetDocumentStatusOrStr
from ..models.enums.x_amz_target_batch_put_document import XAmzTargetBatchPutDocumentOrStr
from ..server.server import Server


class Documents:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DocumentsWithRawResponse(client, server, auth)

    def batch_delete_document(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceDocumentsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes one or more documents from an index. The documents must have been added with the BatchPutDocument
        API. The documents are deleted asynchronously. You can see the progress of the deletion by using Amazon Web
        Services CloudWatch. Any error messages related to the processing of the batch are sent to your Amazon Web
        Services CloudWatch log. You can also use the BatchGetDocumentStatus API to monitor the progress of deleting
        your documents. Deleting documents from an index using BatchDeleteDocument could take up to an hour or more,
        depending on the number of documents you want to delete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_delete_document(x_amz_target, request_options=request_options))

    def batch_get_document_status(
        self,
        x_amz_target: XAmzTargetBatchGetDocumentStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the indexing status for one or more documents submitted with the BatchPutDocument API. When you use
        the BatchPutDocument API, documents are indexed asynchronously. You can use the BatchGetDocumentStatus API to
        get the current status of a list of documents so that you can determine if they have been successfully indexed.
        You can also use the BatchGetDocumentStatus API to check the status of the BatchDeleteDocument API. When a
        document is deleted from the index, Amazon Kendra returns NOT_FOUND as the status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_get_document_status(x_amz_target, request_options=request_options))

    def batch_put_document(
        self, x_amz_target: XAmzTargetBatchPutDocumentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds one or more documents to an index. The BatchPutDocument API enables you to ingest inline documents or a
        set of documents stored in an Amazon S3 bucket. Use this API to ingest your text and unstructured text into an
        index, add custom attributes to the documents, and to attach an access control list to the documents added to
        the index. The documents are indexed asynchronously. You can see the progress of the batch using Amazon Web
        Services CloudWatch. Any error messages related to processing the batch are sent to your Amazon Web Services
        CloudWatch log. You can also use the BatchGetDocumentStatus API to monitor the progress of indexing your
        documents. For an example of ingesting inline documents using Python and Java SDKs, see Adding files directly to
        an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_put_document(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DocumentsWithRawResponse:
        return self._with_raw_response


class AsyncDocuments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDocumentsWithRawResponse(client, server, auth)

    async def batch_delete_document(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceDocumentsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes one or more documents from an index. The documents must have been added with the BatchPutDocument
        API. The documents are deleted asynchronously. You can see the progress of the deletion by using Amazon Web
        Services CloudWatch. Any error messages related to the processing of the batch are sent to your Amazon Web
        Services CloudWatch log. You can also use the BatchGetDocumentStatus API to monitor the progress of deleting
        your documents. Deleting documents from an index using BatchDeleteDocument could take up to an hour or more,
        depending on the number of documents you want to delete.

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
            await self._with_raw_response.batch_delete_document(x_amz_target, request_options=request_options)
        )

    async def batch_get_document_status(
        self,
        x_amz_target: XAmzTargetBatchGetDocumentStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the indexing status for one or more documents submitted with the BatchPutDocument API. When you use
        the BatchPutDocument API, documents are indexed asynchronously. You can use the BatchGetDocumentStatus API to
        get the current status of a list of documents so that you can determine if they have been successfully indexed.
        You can also use the BatchGetDocumentStatus API to check the status of the BatchDeleteDocument API. When a
        document is deleted from the index, Amazon Kendra returns NOT_FOUND as the status.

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
            await self._with_raw_response.batch_get_document_status(x_amz_target, request_options=request_options)
        )

    async def batch_put_document(
        self, x_amz_target: XAmzTargetBatchPutDocumentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds one or more documents to an index. The BatchPutDocument API enables you to ingest inline documents or a
        set of documents stored in an Amazon S3 bucket. Use this API to ingest your text and unstructured text into an
        index, add custom attributes to the documents, and to attach an access control list to the documents added to
        the index. The documents are indexed asynchronously. You can see the progress of the batch using Amazon Web
        Services CloudWatch. Any error messages related to processing the batch are sent to your Amazon Web Services
        CloudWatch log. You can also use the BatchGetDocumentStatus API to monitor the progress of indexing your
        documents. For an example of ingesting inline documents using Python and Java SDKs, see Adding files directly to
        an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.batch_put_document(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDocumentsWithRawResponse:
        return self._with_raw_response


class DocumentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_delete_document(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceDocumentsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDeleteDocumentErrorBody]:
        """Removes one or more documents from an index. The documents must have been added with the BatchPutDocument
        API. The documents are deleted asynchronously. You can see the progress of the deletion by using Amazon Web
        Services CloudWatch. Any error messages related to the processing of the batch are sent to your Amazon Web
        Services CloudWatch log. You can also use the BatchGetDocumentStatus API to monitor the progress of deleting
        your documents. Deleting documents from an index using BatchDeleteDocument could take up to an hour or more,
        depending on the number of documents you want to delete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchDeleteDocument"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceDocumentsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_delete_document_error_mapper,
            request_options=request_options,
        )

    def batch_get_document_status(
        self,
        x_amz_target: XAmzTargetBatchGetDocumentStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetDocumentStatusErrorBody]:
        """Returns the indexing status for one or more documents submitted with the BatchPutDocument API. When you use
        the BatchPutDocument API, documents are indexed asynchronously. You can use the BatchGetDocumentStatus API to
        get the current status of a list of documents so that you can determine if they have been successfully indexed.
        You can also use the BatchGetDocumentStatus API to check the status of the BatchDeleteDocument API. When a
        document is deleted from the index, Amazon Kendra returns NOT_FOUND as the status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetDocumentStatus"),
            headers=[
                param[XAmzTargetBatchGetDocumentStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_document_status_error_mapper,
            request_options=request_options,
        )

    def batch_put_document(
        self, x_amz_target: XAmzTargetBatchPutDocumentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchPutDocumentErrorBody]:
        """Adds one or more documents to an index. The BatchPutDocument API enables you to ingest inline documents or a
        set of documents stored in an Amazon S3 bucket. Use this API to ingest your text and unstructured text into an
        index, add custom attributes to the documents, and to attach an access control list to the documents added to
        the index. The documents are indexed asynchronously. You can see the progress of the batch using Amazon Web
        Services CloudWatch. Any error messages related to processing the batch are sent to your Amazon Web Services
        CloudWatch log. You can also use the BatchGetDocumentStatus API to monitor the progress of indexing your
        documents. For an example of ingesting inline documents using Python and Java SDKs, see Adding files directly to
        an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchPutDocument"),
            headers=[
                param[XAmzTargetBatchPutDocumentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_put_document_error_mapper,
            request_options=request_options,
        )


class AsyncDocumentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_delete_document(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceDocumentsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDeleteDocumentErrorBody]:
        """Removes one or more documents from an index. The documents must have been added with the BatchPutDocument
        API. The documents are deleted asynchronously. You can see the progress of the deletion by using Amazon Web
        Services CloudWatch. Any error messages related to the processing of the batch are sent to your Amazon Web
        Services CloudWatch log. You can also use the BatchGetDocumentStatus API to monitor the progress of deleting
        your documents. Deleting documents from an index using BatchDeleteDocument could take up to an hour or more,
        depending on the number of documents you want to delete.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchDeleteDocument"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceDocumentsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_delete_document_error_mapper,
            request_options=request_options,
        )

    async def batch_get_document_status(
        self,
        x_amz_target: XAmzTargetBatchGetDocumentStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetDocumentStatusErrorBody]:
        """Returns the indexing status for one or more documents submitted with the BatchPutDocument API. When you use
        the BatchPutDocument API, documents are indexed asynchronously. You can use the BatchGetDocumentStatus API to
        get the current status of a list of documents so that you can determine if they have been successfully indexed.
        You can also use the BatchGetDocumentStatus API to check the status of the BatchDeleteDocument API. When a
        document is deleted from the index, Amazon Kendra returns NOT_FOUND as the status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetDocumentStatus"),
            headers=[
                param[XAmzTargetBatchGetDocumentStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_document_status_error_mapper,
            request_options=request_options,
        )

    async def batch_put_document(
        self, x_amz_target: XAmzTargetBatchPutDocumentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchPutDocumentErrorBody]:
        """Adds one or more documents to an index. The BatchPutDocument API enables you to ingest inline documents or a
        set of documents stored in an Amazon S3 bucket. Use this API to ingest your text and unstructured text into an
        index, add custom attributes to the documents, and to attach an access control list to the documents added to
        the index. The documents are indexed asynchronously. You can see the progress of the batch using Amazon Web
        Services CloudWatch. Any error messages related to processing the batch are sent to your Amazon Web Services
        CloudWatch log. You can also use the BatchGetDocumentStatus API to monitor the progress of indexing your
        documents. For an example of ingesting inline documents using Python and Java SDKs, see Adding files directly to
        an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchPutDocument"),
            headers=[
                param[XAmzTargetBatchPutDocumentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_put_document_error_mapper,
            request_options=request_options,
        )
