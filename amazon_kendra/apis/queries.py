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
from ..errors.query2_error import Query2ErrorBody, query2_error_mapper
from ..errors.retrieve2_error import Retrieve2ErrorBody, retrieve2_error_mapper
from ..models.enums.x_amz_target_query import XAmzTargetQueryOrStr
from ..models.enums.x_amz_target_retrieve import XAmzTargetRetrieveOrStr
from ..server.server import Server


class Queries:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = QueriesWithRawResponse(client, server, auth)

    def query2(
        self, x_amz_target: XAmzTargetQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Searches an index given an input query. If you are working with large language models (LLMs) or implementing
        retrieval augmented generation (RAG) systems, you can use Amazon Kendra's Retrieve API, which can return longer
        semantically relevant passages. We recommend using the Retrieve API instead of filing a service limit increase
        to increase the Query API document excerpt length. You can configure boosting or relevance tuning at the query
        level to override boosting at the index level, filter based on document fields/attributes and faceted search,
        and filter based on the user or their group access to documents. You can also include certain fields in the
        response that might provide useful additional information. A query response contains three types of results.
        Relevant suggested answers. The answers can be either a text excerpt or table excerpt. The answer can be
        highlighted in the excerpt. Matching FAQs or questions-answer from your FAQ file. Relevant documents. This
        result type includes an excerpt of the document with the document title. The searched terms can be highlighted
        in the excerpt. You can specify that the query return only one type of result using the QueryResultTypeFilt

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.query2(x_amz_target, request_options=request_options))

    def retrieve2(
        self, x_amz_target: XAmzTargetRetrieveOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves relevant passages or text excerpts given an input query. This API is similar to the Query API.
        However, by default, the Query API only returns excerpt passages of up to 100 token words. With the Retrieve
        API, you can retrieve longer passages of up to 200 token words and up to 100 semantically relevant passages.
        This doesn't include question-answer or FAQ type responses from your index. The passages are text excerpts that
        can be semantically extracted from multiple documents and multiple parts of the same document. If in extreme
        cases your documents produce zero passages using the Retrieve API, you can alternatively use the Query API and
        its types of responses. You can also do the following: Override boosting at the index level Filter based on
        document fields or attributes Filter based on the user or their group access to documents View the confidence
        score bucket for a retrieved passage result. The confidence bucket provides a relative ranking that indicates
        how confident Amazon Kendra is that the response is relevant to the query. Confidence score buckets are
        currently available only for English. You can also include certain fields in the response that might provide
        usef

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.retrieve2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> QueriesWithRawResponse:
        return self._with_raw_response


class AsyncQueries:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncQueriesWithRawResponse(client, server, auth)

    async def query2(
        self, x_amz_target: XAmzTargetQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Searches an index given an input query. If you are working with large language models (LLMs) or implementing
        retrieval augmented generation (RAG) systems, you can use Amazon Kendra's Retrieve API, which can return longer
        semantically relevant passages. We recommend using the Retrieve API instead of filing a service limit increase
        to increase the Query API document excerpt length. You can configure boosting or relevance tuning at the query
        level to override boosting at the index level, filter based on document fields/attributes and faceted search,
        and filter based on the user or their group access to documents. You can also include certain fields in the
        response that might provide useful additional information. A query response contains three types of results.
        Relevant suggested answers. The answers can be either a text excerpt or table excerpt. The answer can be
        highlighted in the excerpt. Matching FAQs or questions-answer from your FAQ file. Relevant documents. This
        result type includes an excerpt of the document with the document title. The searched terms can be highlighted
        in the excerpt. You can specify that the query return only one type of result using the QueryResultTypeFilt

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.query2(x_amz_target, request_options=request_options))

    async def retrieve2(
        self, x_amz_target: XAmzTargetRetrieveOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves relevant passages or text excerpts given an input query. This API is similar to the Query API.
        However, by default, the Query API only returns excerpt passages of up to 100 token words. With the Retrieve
        API, you can retrieve longer passages of up to 200 token words and up to 100 semantically relevant passages.
        This doesn't include question-answer or FAQ type responses from your index. The passages are text excerpts that
        can be semantically extracted from multiple documents and multiple parts of the same document. If in extreme
        cases your documents produce zero passages using the Retrieve API, you can alternatively use the Query API and
        its types of responses. You can also do the following: Override boosting at the index level Filter based on
        document fields or attributes Filter based on the user or their group access to documents View the confidence
        score bucket for a retrieved passage result. The confidence bucket provides a relative ranking that indicates
        how confident Amazon Kendra is that the response is relevant to the query. Confidence score buckets are
        currently available only for English. You can also include certain fields in the response that might provide
        usef

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.retrieve2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncQueriesWithRawResponse:
        return self._with_raw_response


class QueriesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def query2(
        self, x_amz_target: XAmzTargetQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, Query2ErrorBody]:
        """Searches an index given an input query. If you are working with large language models (LLMs) or implementing
        retrieval augmented generation (RAG) systems, you can use Amazon Kendra's Retrieve API, which can return longer
        semantically relevant passages. We recommend using the Retrieve API instead of filing a service limit increase
        to increase the Query API document excerpt length. You can configure boosting or relevance tuning at the query
        level to override boosting at the index level, filter based on document fields/attributes and faceted search,
        and filter based on the user or their group access to documents. You can also include certain fields in the
        response that might provide useful additional information. A query response contains three types of results.
        Relevant suggested answers. The answers can be either a text excerpt or table excerpt. The answer can be
        highlighted in the excerpt. Matching FAQs or questions-answer from your FAQ file. Relevant documents. This
        result type includes an excerpt of the document with the document title. The searched terms can be highlighted
        in the excerpt. You can specify that the query return only one type of result using the QueryResultTypeFilt

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Query"),
            headers=[
                param[XAmzTargetQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=query2_error_mapper,
            request_options=request_options,
        )

    def retrieve2(
        self, x_amz_target: XAmzTargetRetrieveOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, Retrieve2ErrorBody]:
        """Retrieves relevant passages or text excerpts given an input query. This API is similar to the Query API.
        However, by default, the Query API only returns excerpt passages of up to 100 token words. With the Retrieve
        API, you can retrieve longer passages of up to 200 token words and up to 100 semantically relevant passages.
        This doesn't include question-answer or FAQ type responses from your index. The passages are text excerpts that
        can be semantically extracted from multiple documents and multiple parts of the same document. If in extreme
        cases your documents produce zero passages using the Retrieve API, you can alternatively use the Query API and
        its types of responses. You can also do the following: Override boosting at the index level Filter based on
        document fields or attributes Filter based on the user or their group access to documents View the confidence
        score bucket for a retrieved passage result. The confidence bucket provides a relative ranking that indicates
        how confident Amazon Kendra is that the response is relevant to the query. Confidence score buckets are
        currently available only for English. You can also include certain fields in the response that might provide
        usef

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Retrieve"),
            headers=[
                param[XAmzTargetRetrieveOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=retrieve2_error_mapper,
            request_options=request_options,
        )


class AsyncQueriesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def query2(
        self, x_amz_target: XAmzTargetQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, Query2ErrorBody]:
        """Searches an index given an input query. If you are working with large language models (LLMs) or implementing
        retrieval augmented generation (RAG) systems, you can use Amazon Kendra's Retrieve API, which can return longer
        semantically relevant passages. We recommend using the Retrieve API instead of filing a service limit increase
        to increase the Query API document excerpt length. You can configure boosting or relevance tuning at the query
        level to override boosting at the index level, filter based on document fields/attributes and faceted search,
        and filter based on the user or their group access to documents. You can also include certain fields in the
        response that might provide useful additional information. A query response contains three types of results.
        Relevant suggested answers. The answers can be either a text excerpt or table excerpt. The answer can be
        highlighted in the excerpt. Matching FAQs or questions-answer from your FAQ file. Relevant documents. This
        result type includes an excerpt of the document with the document title. The searched terms can be highlighted
        in the excerpt. You can specify that the query return only one type of result using the QueryResultTypeFilt

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Query"),
            headers=[
                param[XAmzTargetQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=query2_error_mapper,
            request_options=request_options,
        )

    async def retrieve2(
        self, x_amz_target: XAmzTargetRetrieveOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, Retrieve2ErrorBody]:
        """Retrieves relevant passages or text excerpts given an input query. This API is similar to the Query API.
        However, by default, the Query API only returns excerpt passages of up to 100 token words. With the Retrieve
        API, you can retrieve longer passages of up to 200 token words and up to 100 semantically relevant passages.
        This doesn't include question-answer or FAQ type responses from your index. The passages are text excerpts that
        can be semantically extracted from multiple documents and multiple parts of the same document. If in extreme
        cases your documents produce zero passages using the Retrieve API, you can alternatively use the Query API and
        its types of responses. You can also do the following: Override boosting at the index level Filter based on
        document fields or attributes Filter based on the user or their group access to documents View the confidence
        score bucket for a retrieved passage result. The confidence bucket provides a relative ranking that indicates
        how confident Amazon Kendra is that the response is relevant to the query. Confidence score buckets are
        currently available only for English. You can also include certain fields in the response that might provide
        usef

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#Retrieve"),
            headers=[
                param[XAmzTargetRetrieveOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=retrieve2_error_mapper,
            request_options=request_options,
        )
