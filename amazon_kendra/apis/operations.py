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
from ..errors.associate_entities_to_experience_error import (
    AssociateEntitiesToExperienceErrorBody,
    associate_entities_to_experience_error_mapper,
)
from ..errors.associate_personas_to_entities_error import (
    AssociatePersonasToEntitiesErrorBody,
    associate_personas_to_entities_error_mapper,
)
from ..errors.batch_get_document_status2_error import (
    BatchGetDocumentStatus2ErrorBody,
    batch_get_document_status2_error_mapper,
)
from ..errors.clear_query_suggestions_error import ClearQuerySuggestionsErrorBody, clear_query_suggestions_error_mapper
from ..errors.describe_query_suggestions_config_error import (
    DescribeQuerySuggestionsConfigErrorBody,
    describe_query_suggestions_config_error_mapper,
)
from ..errors.disassociate_entities_from_experience_error import (
    DisassociateEntitiesFromExperienceErrorBody,
    disassociate_entities_from_experience_error_mapper,
)
from ..errors.disassociate_personas_from_entities_error import (
    DisassociatePersonasFromEntitiesErrorBody,
    disassociate_personas_from_entities_error_mapper,
)
from ..errors.get_snapshots_error import GetSnapshotsErrorBody, get_snapshots_error_mapper
from ..errors.list_entity_personas_error import ListEntityPersonasErrorBody, list_entity_personas_error_mapper
from ..errors.list_experience_entities_error import (
    ListExperienceEntitiesErrorBody,
    list_experience_entities_error_mapper,
)
from ..errors.list_groups_older_than_ordering_id_error import (
    ListGroupsOlderThanOrderingIdErrorBody,
    list_groups_older_than_ordering_id_error_mapper,
)
from ..errors.list_indices_error import ListIndicesErrorBody, list_indices_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.list_thesauri_error import ListThesauriErrorBody, list_thesauri_error_mapper
from ..errors.query_error import QueryErrorBody, query_error_mapper
from ..errors.rescore_error import RescoreErrorBody, rescore_error_mapper
from ..errors.retrieve_error import RetrieveErrorBody, retrieve_error_mapper
from ..errors.submit_feedback_error import SubmitFeedbackErrorBody, submit_feedback_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_query_suggestions_config_error import (
    UpdateQuerySuggestionsConfigErrorBody,
    update_query_suggestions_config_error_mapper,
)
from ..models.enums.x_amz_target_associate_entities_to_experience import XAmzTargetAssociateEntitiesToExperienceOrStr
from ..models.enums.x_amz_target_associate_personas_to_entities import XAmzTargetAssociatePersonasToEntitiesOrStr
from ..models.enums.x_amz_target_aws_kendra_frontend_service_operations_api import (
    XAmzTargetAwsKendraFrontendServiceOperationsApiOrStr,
)
from ..models.enums.x_amz_target_batch_get_document_status import XAmzTargetBatchGetDocumentStatusOrStr
from ..models.enums.x_amz_target_describe_query_suggestions_config import XAmzTargetDescribeQuerySuggestionsConfigOrStr
from ..models.enums.x_amz_target_disassociate_entities_from_experience import (
    XAmzTargetDisassociateEntitiesFromExperienceOrStr,
)
from ..models.enums.x_amz_target_disassociate_personas_from_entities import (
    XAmzTargetDisassociatePersonasFromEntitiesOrStr,
)
from ..models.enums.x_amz_target_get_snapshots import XAmzTargetGetSnapshotsOrStr
from ..models.enums.x_amz_target_list_entity_personas import XAmzTargetListEntityPersonasOrStr
from ..models.enums.x_amz_target_list_experience_entities import XAmzTargetListExperienceEntitiesOrStr
from ..models.enums.x_amz_target_list_groups_older_than_ordering_id import XAmzTargetListGroupsOlderThanOrderingIdOrStr
from ..models.enums.x_amz_target_list_indices import XAmzTargetListIndicesOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_list_thesauri import XAmzTargetListThesauriOrStr
from ..models.enums.x_amz_target_query import XAmzTargetQueryOrStr
from ..models.enums.x_amz_target_rescore import XAmzTargetRescoreOrStr
from ..models.enums.x_amz_target_retrieve import XAmzTargetRetrieveOrStr
from ..models.enums.x_amz_target_submit_feedback import XAmzTargetSubmitFeedbackOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_query_suggestions_config import XAmzTargetUpdateQuerySuggestionsConfigOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def associate_entities_to_experience(
        self,
        x_amz_target: XAmzTargetAssociateEntitiesToExperienceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Grants users or groups in your IAM Identity Center identity source access to your Amazon Kendra experience.
        You can create an Amazon Kendra experience such as a search application. For more information on creating a
        search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceAlreadyExistException; ValidationException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.associate_entities_to_experience(x_amz_target, request_options=request_options)
        )

    def associate_personas_to_entities(
        self,
        x_amz_target: XAmzTargetAssociatePersonasToEntitiesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Defines the specific permissions of users or groups in your IAM Identity Center identity source with access
        to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For
        more information on creating a search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceAlreadyExistException; ValidationException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.associate_personas_to_entities(x_amz_target, request_options=request_options)
        )

    def batch_get_document_status2(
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
        return unwrap(self._with_raw_response.batch_get_document_status2(x_amz_target, request_options=request_options))

    def clear_query_suggestions(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Clears existing query suggestions from an index. This deletes existing suggestions only, not the queries in
        the query log. After you clear suggestions, Amazon Kendra learns new suggestions based on new queries added to
        the query log from the time you cleared suggestions. If you do not see any new suggestions, then please allow
        Amazon Kendra to collect enough queries to learn new suggestions. ClearQuerySuggestions is currently not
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
        return unwrap(self._with_raw_response.clear_query_suggestions(x_amz_target, request_options=request_options))

    def describe_query_suggestions_config(
        self,
        x_amz_target: XAmzTargetDescribeQuerySuggestionsConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information on the settings of query suggestions for an index. This is used to check the current
        settings applied to query suggestions. DescribeQuerySuggestionsConfig is currently not supported in the Amazon
        Web Services GovCloud (US-West) region.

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
            self._with_raw_response.describe_query_suggestions_config(x_amz_target, request_options=request_options)
        )

    def disassociate_entities_from_experience(
        self,
        x_amz_target: XAmzTargetDisassociateEntitiesFromExperienceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Prevents users or groups in your IAM Identity Center identity source from accessing your Amazon Kendra
        experience. You can create an Amazon Kendra experience such as a search application. For more information on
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
        return unwrap(
            self._with_raw_response.disassociate_entities_from_experience(x_amz_target, request_options=request_options)
        )

    def disassociate_personas_from_entities(
        self,
        x_amz_target: XAmzTargetDisassociatePersonasFromEntitiesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specific permissions of users or groups in your IAM Identity Center identity source with access
        to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For
        more information on creating a search application experience, see Building a search experience with no code.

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
            self._with_raw_response.disassociate_personas_from_entities(x_amz_target, request_options=request_options)
        )

    def get_snapshots(
        self, x_amz_target: XAmzTargetGetSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves search metrics data. The data provides a snapshot of how your users interact with your search
        application and how effective the application is.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidRequestException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_snapshots(x_amz_target, request_options=request_options))

    def list_entity_personas(
        self, x_amz_target: XAmzTargetListEntityPersonasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists specific permissions of users and groups with access to your Amazon Kendra experience.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_entity_personas(x_amz_target, request_options=request_options))

    def list_experience_entities(
        self,
        x_amz_target: XAmzTargetListExperienceEntitiesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists users or groups in your IAM Identity Center identity source that are granted access to your Amazon
        Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information
        on creating a search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_experience_entities(x_amz_target, request_options=request_options))

    def list_groups_older_than_ordering_id(
        self,
        x_amz_target: XAmzTargetListGroupsOlderThanOrderingIdOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides a list of groups that are mapped to users before a given ordering or timestamp identifier.
        ListGroupsOlderThanOrderingId is currently not supported in the Amazon Web Services GovCloud (US-West) region.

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
            self._with_raw_response.list_groups_older_than_ordering_id(x_amz_target, request_options=request_options)
        )

    def list_indices(
        self, x_amz_target: XAmzTargetListIndicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the Amazon Kendra indexes that you created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_indices(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a list of tags associated with a resource. Indexes, FAQs, data sources, and other resources can have
        tags associated with them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceUnavailableException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def list_thesauri(
        self, x_amz_target: XAmzTargetListThesauriOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the thesauri for an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_thesauri(x_amz_target, request_options=request_options))

    def query(self, x_amz_target: XAmzTargetQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None:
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
        return unwrap(self._with_raw_response.query(x_amz_target, request_options=request_options))

    def rescore(
        self, x_amz_target: XAmzTargetRescoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Rescores or re-ranks search results from a search service such as OpenSearch (self managed). You use the
        semantic search capabilities of Amazon Kendra Intelligent Ranking to improve the search service's results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.rescore(x_amz_target, request_options=request_options))

    def retrieve(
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
        return unwrap(self._with_raw_response.retrieve(x_amz_target, request_options=request_options))

    def submit_feedback(
        self, x_amz_target: XAmzTargetSubmitFeedbackOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Enables you to provide feedback to Amazon Kendra to improve the performance of your index. SubmitFeedback is
        currently not supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException;
                ResourceUnavailableException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.submit_feedback(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds the specified tag to the specified index, FAQ, data source, or other resource. If the tag already
        exists, the existing value is replaced with the new value.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceUnavailableException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes a tag from an index, FAQ, data source, or other resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceUnavailableException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def update_query_suggestions_config(
        self,
        x_amz_target: XAmzTargetUpdateQuerySuggestionsConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the settings of query suggestions for an index. Amazon Kendra supports partial updates, so you only
        need to provide the fields you want to update. If an update is currently processing, you need to wait for the
        update to finish before making another update. Updates to query suggestions settings might not take effect right
        away. The time for your updated settings to take effect depends on the updates made and the number of search
        queries in your index. You can still enable/disable query suggestions at any time. UpdateQuerySuggestionsConfig
        is currently not supported in the Amazon Web Services GovCloud (US-West) region.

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
            self._with_raw_response.update_query_suggestions_config(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def associate_entities_to_experience(
        self,
        x_amz_target: XAmzTargetAssociateEntitiesToExperienceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Grants users or groups in your IAM Identity Center identity source access to your Amazon Kendra experience.
        You can create an Amazon Kendra experience such as a search application. For more information on creating a
        search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceAlreadyExistException; ValidationException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_entities_to_experience(
                x_amz_target, request_options=request_options
            ),
        )

    async def associate_personas_to_entities(
        self,
        x_amz_target: XAmzTargetAssociatePersonasToEntitiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Defines the specific permissions of users or groups in your IAM Identity Center identity source with access
        to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For
        more information on creating a search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceAlreadyExistException; ValidationException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_personas_to_entities(x_amz_target, request_options=request_options)
        )

    async def batch_get_document_status2(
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
            await self._with_raw_response.batch_get_document_status2(x_amz_target, request_options=request_options)
        )

    async def clear_query_suggestions(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Clears existing query suggestions from an index. This deletes existing suggestions only, not the queries in
        the query log. After you clear suggestions, Amazon Kendra learns new suggestions based on new queries added to
        the query log from the time you cleared suggestions. If you do not see any new suggestions, then please allow
        Amazon Kendra to collect enough queries to learn new suggestions. ClearQuerySuggestions is currently not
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
            await self._with_raw_response.clear_query_suggestions(x_amz_target, request_options=request_options)
        )

    async def describe_query_suggestions_config(
        self,
        x_amz_target: XAmzTargetDescribeQuerySuggestionsConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information on the settings of query suggestions for an index. This is used to check the current
        settings applied to query suggestions. DescribeQuerySuggestionsConfig is currently not supported in the Amazon
        Web Services GovCloud (US-West) region.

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
            await self._with_raw_response.describe_query_suggestions_config(
                x_amz_target, request_options=request_options
            ),
        )

    async def disassociate_entities_from_experience(
        self,
        x_amz_target: XAmzTargetDisassociateEntitiesFromExperienceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Prevents users or groups in your IAM Identity Center identity source from accessing your Amazon Kendra
        experience. You can create an Amazon Kendra experience such as a search application. For more information on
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
        return unwrap(
            await self._with_raw_response.disassociate_entities_from_experience(
                x_amz_target, request_options=request_options
            ),
        )

    async def disassociate_personas_from_entities(
        self,
        x_amz_target: XAmzTargetDisassociatePersonasFromEntitiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specific permissions of users or groups in your IAM Identity Center identity source with access
        to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For
        more information on creating a search application experience, see Building a search experience with no code.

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
            await self._with_raw_response.disassociate_personas_from_entities(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_snapshots(
        self, x_amz_target: XAmzTargetGetSnapshotsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves search metrics data. The data provides a snapshot of how your users interact with your search
        application and how effective the application is.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidRequestException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_snapshots(x_amz_target, request_options=request_options))

    async def list_entity_personas(
        self,
        x_amz_target: XAmzTargetListEntityPersonasOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists specific permissions of users and groups with access to your Amazon Kendra experience.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_entity_personas(x_amz_target, request_options=request_options))

    async def list_experience_entities(
        self,
        x_amz_target: XAmzTargetListExperienceEntitiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists users or groups in your IAM Identity Center identity source that are granted access to your Amazon
        Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information
        on creating a search application experience, see Building a search experience with no code.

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
            await self._with_raw_response.list_experience_entities(x_amz_target, request_options=request_options)
        )

    async def list_groups_older_than_ordering_id(
        self,
        x_amz_target: XAmzTargetListGroupsOlderThanOrderingIdOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides a list of groups that are mapped to users before a given ordering or timestamp identifier.
        ListGroupsOlderThanOrderingId is currently not supported in the Amazon Web Services GovCloud (US-West) region.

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
            await self._with_raw_response.list_groups_older_than_ordering_id(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_indices(
        self, x_amz_target: XAmzTargetListIndicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the Amazon Kendra indexes that you created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_indices(x_amz_target, request_options=request_options))

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a list of tags associated with a resource. Indexes, FAQs, data sources, and other resources can have
        tags associated with them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceUnavailableException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def list_thesauri(
        self, x_amz_target: XAmzTargetListThesauriOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the thesauri for an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_thesauri(x_amz_target, request_options=request_options))

    async def query(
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
        return unwrap(await self._with_raw_response.query(x_amz_target, request_options=request_options))

    async def rescore(
        self, x_amz_target: XAmzTargetRescoreOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Rescores or re-ranks search results from a search service such as OpenSearch (self managed). You use the
        semantic search capabilities of Amazon Kendra Intelligent Ranking to improve the search service's results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.rescore(x_amz_target, request_options=request_options))

    async def retrieve(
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
        return unwrap(await self._with_raw_response.retrieve(x_amz_target, request_options=request_options))

    async def submit_feedback(
        self, x_amz_target: XAmzTargetSubmitFeedbackOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Enables you to provide feedback to Amazon Kendra to improve the performance of your index. SubmitFeedback is
        currently not supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException;
                ResourceUnavailableException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.submit_feedback(x_amz_target, request_options=request_options))

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds the specified tag to the specified index, FAQ, data source, or other resource. If the tag already
        exists, the existing value is replaced with the new value.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceUnavailableException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes a tag from an index, FAQ, data source, or other resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceUnavailableException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def update_query_suggestions_config(
        self,
        x_amz_target: XAmzTargetUpdateQuerySuggestionsConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the settings of query suggestions for an index. Amazon Kendra supports partial updates, so you only
        need to provide the fields you want to update. If an update is currently processing, you need to wait for the
        update to finish before making another update. Updates to query suggestions settings might not take effect right
        away. The time for your updated settings to take effect depends on the updates made and the number of search
        queries in your index. You can still enable/disable query suggestions at any time. UpdateQuerySuggestionsConfig
        is currently not supported in the Amazon Web Services GovCloud (US-West) region.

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
            await self._with_raw_response.update_query_suggestions_config(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_entities_to_experience(
        self,
        x_amz_target: XAmzTargetAssociateEntitiesToExperienceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateEntitiesToExperienceErrorBody]:
        """Grants users or groups in your IAM Identity Center identity source access to your Amazon Kendra experience.
        You can create an Amazon Kendra experience such as a search application. For more information on creating a
        search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateEntitiesToExperience"),
            headers=[
                param[XAmzTargetAssociateEntitiesToExperienceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_entities_to_experience_error_mapper,
            request_options=request_options,
        )

    def associate_personas_to_entities(
        self,
        x_amz_target: XAmzTargetAssociatePersonasToEntitiesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociatePersonasToEntitiesErrorBody]:
        """Defines the specific permissions of users or groups in your IAM Identity Center identity source with access
        to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For
        more information on creating a search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociatePersonasToEntities"),
            headers=[
                param[XAmzTargetAssociatePersonasToEntitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_personas_to_entities_error_mapper,
            request_options=request_options,
        )

    def batch_get_document_status2(
        self,
        x_amz_target: XAmzTargetBatchGetDocumentStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetDocumentStatus2ErrorBody]:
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
            error_mapper=batch_get_document_status2_error_mapper,
            request_options=request_options,
        )

    def clear_query_suggestions(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ClearQuerySuggestionsErrorBody]:
        """Clears existing query suggestions from an index. This deletes existing suggestions only, not the queries in
        the query log. After you clear suggestions, Amazon Kendra learns new suggestions based on new queries added to
        the query log from the time you cleared suggestions. If you do not see any new suggestions, then please allow
        Amazon Kendra to collect enough queries to learn new suggestions. ClearQuerySuggestions is currently not
        supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ClearQuerySuggestions"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=clear_query_suggestions_error_mapper,
            request_options=request_options,
        )

    def describe_query_suggestions_config(
        self,
        x_amz_target: XAmzTargetDescribeQuerySuggestionsConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeQuerySuggestionsConfigErrorBody]:
        """Gets information on the settings of query suggestions for an index. This is used to check the current
        settings applied to query suggestions. DescribeQuerySuggestionsConfig is currently not supported in the Amazon
        Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeQuerySuggestionsConfig"),
            headers=[
                param[XAmzTargetDescribeQuerySuggestionsConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_query_suggestions_config_error_mapper,
            request_options=request_options,
        )

    def disassociate_entities_from_experience(
        self,
        x_amz_target: XAmzTargetDisassociateEntitiesFromExperienceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateEntitiesFromExperienceErrorBody]:
        """Prevents users or groups in your IAM Identity Center identity source from accessing your Amazon Kendra
        experience. You can create an Amazon Kendra experience such as a search application. For more information on
        creating a search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateEntitiesFromExperience"),
            headers=[
                param[XAmzTargetDisassociateEntitiesFromExperienceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_entities_from_experience_error_mapper,
            request_options=request_options,
        )

    def disassociate_personas_from_entities(
        self,
        x_amz_target: XAmzTargetDisassociatePersonasFromEntitiesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociatePersonasFromEntitiesErrorBody]:
        """Removes the specific permissions of users or groups in your IAM Identity Center identity source with access
        to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For
        more information on creating a search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociatePersonasFromEntities"),
            headers=[
                param[XAmzTargetDisassociatePersonasFromEntitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_personas_from_entities_error_mapper,
            request_options=request_options,
        )

    def get_snapshots(
        self, x_amz_target: XAmzTargetGetSnapshotsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetSnapshotsErrorBody]:
        """Retrieves search metrics data. The data provides a snapshot of how your users interact with your search
        application and how effective the application is.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSnapshots"),
            headers=[
                param[XAmzTargetGetSnapshotsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_snapshots_error_mapper,
            request_options=request_options,
        )

    def list_entity_personas(
        self, x_amz_target: XAmzTargetListEntityPersonasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListEntityPersonasErrorBody]:
        """Lists specific permissions of users and groups with access to your Amazon Kendra experience.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEntityPersonas"),
            headers=[
                param[XAmzTargetListEntityPersonasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_entity_personas_error_mapper,
            request_options=request_options,
        )

    def list_experience_entities(
        self,
        x_amz_target: XAmzTargetListExperienceEntitiesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListExperienceEntitiesErrorBody]:
        """Lists users or groups in your IAM Identity Center identity source that are granted access to your Amazon
        Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information
        on creating a search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListExperienceEntities"),
            headers=[
                param[XAmzTargetListExperienceEntitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_experience_entities_error_mapper,
            request_options=request_options,
        )

    def list_groups_older_than_ordering_id(
        self,
        x_amz_target: XAmzTargetListGroupsOlderThanOrderingIdOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListGroupsOlderThanOrderingIdErrorBody]:
        """Provides a list of groups that are mapped to users before a given ordering or timestamp identifier.
        ListGroupsOlderThanOrderingId is currently not supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListGroupsOlderThanOrderingId"),
            headers=[
                param[XAmzTargetListGroupsOlderThanOrderingIdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_groups_older_than_ordering_id_error_mapper,
            request_options=request_options,
        )

    def list_indices(
        self, x_amz_target: XAmzTargetListIndicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListIndicesErrorBody]:
        """Lists the Amazon Kendra indexes that you created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListIndices"),
            headers=[
                param[XAmzTargetListIndicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_indices_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Gets a list of tags associated with a resource. Indexes, FAQs, data sources, and other resources can have
        tags associated with them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def list_thesauri(
        self, x_amz_target: XAmzTargetListThesauriOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListThesauriErrorBody]:
        """Lists the thesauri for an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListThesauri"),
            headers=[
                param[XAmzTargetListThesauriOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_thesauri_error_mapper,
            request_options=request_options,
        )

    def query(
        self, x_amz_target: XAmzTargetQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, QueryErrorBody]:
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
            error_mapper=query_error_mapper,
            request_options=request_options,
        )

    def rescore(
        self, x_amz_target: XAmzTargetRescoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RescoreErrorBody]:
        """Rescores or re-ranks search results from a search service such as OpenSearch (self managed). You use the
        semantic search capabilities of Amazon Kendra Intelligent Ranking to improve the search service's results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#Rescore"),
            headers=[
                param[XAmzTargetRescoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=rescore_error_mapper,
            request_options=request_options,
        )

    def retrieve(
        self, x_amz_target: XAmzTargetRetrieveOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RetrieveErrorBody]:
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
            error_mapper=retrieve_error_mapper,
            request_options=request_options,
        )

    def submit_feedback(
        self, x_amz_target: XAmzTargetSubmitFeedbackOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SubmitFeedbackErrorBody]:
        """Enables you to provide feedback to Amazon Kendra to improve the performance of your index. SubmitFeedback is
        currently not supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SubmitFeedback"),
            headers=[
                param[XAmzTargetSubmitFeedbackOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=submit_feedback_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds the specified tag to the specified index, FAQ, data source, or other resource. If the tag already
        exists, the existing value is replaced with the new value.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes a tag from an index, FAQ, data source, or other resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_query_suggestions_config(
        self,
        x_amz_target: XAmzTargetUpdateQuerySuggestionsConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateQuerySuggestionsConfigErrorBody]:
        """Updates the settings of query suggestions for an index. Amazon Kendra supports partial updates, so you only
        need to provide the fields you want to update. If an update is currently processing, you need to wait for the
        update to finish before making another update. Updates to query suggestions settings might not take effect right
        away. The time for your updated settings to take effect depends on the updates made and the number of search
        queries in your index. You can still enable/disable query suggestions at any time. UpdateQuerySuggestionsConfig
        is currently not supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateQuerySuggestionsConfig"),
            headers=[
                param[XAmzTargetUpdateQuerySuggestionsConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_query_suggestions_config_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_entities_to_experience(
        self,
        x_amz_target: XAmzTargetAssociateEntitiesToExperienceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateEntitiesToExperienceErrorBody]:
        """Grants users or groups in your IAM Identity Center identity source access to your Amazon Kendra experience.
        You can create an Amazon Kendra experience such as a search application. For more information on creating a
        search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateEntitiesToExperience"),
            headers=[
                param[XAmzTargetAssociateEntitiesToExperienceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_entities_to_experience_error_mapper,
            request_options=request_options,
        )

    async def associate_personas_to_entities(
        self,
        x_amz_target: XAmzTargetAssociatePersonasToEntitiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociatePersonasToEntitiesErrorBody]:
        """Defines the specific permissions of users or groups in your IAM Identity Center identity source with access
        to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For
        more information on creating a search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociatePersonasToEntities"),
            headers=[
                param[XAmzTargetAssociatePersonasToEntitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_personas_to_entities_error_mapper,
            request_options=request_options,
        )

    async def batch_get_document_status2(
        self,
        x_amz_target: XAmzTargetBatchGetDocumentStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetDocumentStatus2ErrorBody]:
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
            error_mapper=batch_get_document_status2_error_mapper,
            request_options=request_options,
        )

    async def clear_query_suggestions(
        self,
        x_amz_target: XAmzTargetAwsKendraFrontendServiceOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ClearQuerySuggestionsErrorBody]:
        """Clears existing query suggestions from an index. This deletes existing suggestions only, not the queries in
        the query log. After you clear suggestions, Amazon Kendra learns new suggestions based on new queries added to
        the query log from the time you cleared suggestions. If you do not see any new suggestions, then please allow
        Amazon Kendra to collect enough queries to learn new suggestions. ClearQuerySuggestions is currently not
        supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ClearQuerySuggestions"),
            headers=[
                param[XAmzTargetAwsKendraFrontendServiceOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=clear_query_suggestions_error_mapper,
            request_options=request_options,
        )

    async def describe_query_suggestions_config(
        self,
        x_amz_target: XAmzTargetDescribeQuerySuggestionsConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeQuerySuggestionsConfigErrorBody]:
        """Gets information on the settings of query suggestions for an index. This is used to check the current
        settings applied to query suggestions. DescribeQuerySuggestionsConfig is currently not supported in the Amazon
        Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeQuerySuggestionsConfig"),
            headers=[
                param[XAmzTargetDescribeQuerySuggestionsConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_query_suggestions_config_error_mapper,
            request_options=request_options,
        )

    async def disassociate_entities_from_experience(
        self,
        x_amz_target: XAmzTargetDisassociateEntitiesFromExperienceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateEntitiesFromExperienceErrorBody]:
        """Prevents users or groups in your IAM Identity Center identity source from accessing your Amazon Kendra
        experience. You can create an Amazon Kendra experience such as a search application. For more information on
        creating a search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateEntitiesFromExperience"),
            headers=[
                param[XAmzTargetDisassociateEntitiesFromExperienceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_entities_from_experience_error_mapper,
            request_options=request_options,
        )

    async def disassociate_personas_from_entities(
        self,
        x_amz_target: XAmzTargetDisassociatePersonasFromEntitiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociatePersonasFromEntitiesErrorBody]:
        """Removes the specific permissions of users or groups in your IAM Identity Center identity source with access
        to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For
        more information on creating a search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociatePersonasFromEntities"),
            headers=[
                param[XAmzTargetDisassociatePersonasFromEntitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_personas_from_entities_error_mapper,
            request_options=request_options,
        )

    async def get_snapshots(
        self, x_amz_target: XAmzTargetGetSnapshotsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetSnapshotsErrorBody]:
        """Retrieves search metrics data. The data provides a snapshot of how your users interact with your search
        application and how effective the application is.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSnapshots"),
            headers=[
                param[XAmzTargetGetSnapshotsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_snapshots_error_mapper,
            request_options=request_options,
        )

    async def list_entity_personas(
        self,
        x_amz_target: XAmzTargetListEntityPersonasOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListEntityPersonasErrorBody]:
        """Lists specific permissions of users and groups with access to your Amazon Kendra experience.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEntityPersonas"),
            headers=[
                param[XAmzTargetListEntityPersonasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_entity_personas_error_mapper,
            request_options=request_options,
        )

    async def list_experience_entities(
        self,
        x_amz_target: XAmzTargetListExperienceEntitiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListExperienceEntitiesErrorBody]:
        """Lists users or groups in your IAM Identity Center identity source that are granted access to your Amazon
        Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information
        on creating a search application experience, see Building a search experience with no code.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListExperienceEntities"),
            headers=[
                param[XAmzTargetListExperienceEntitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_experience_entities_error_mapper,
            request_options=request_options,
        )

    async def list_groups_older_than_ordering_id(
        self,
        x_amz_target: XAmzTargetListGroupsOlderThanOrderingIdOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListGroupsOlderThanOrderingIdErrorBody]:
        """Provides a list of groups that are mapped to users before a given ordering or timestamp identifier.
        ListGroupsOlderThanOrderingId is currently not supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListGroupsOlderThanOrderingId"),
            headers=[
                param[XAmzTargetListGroupsOlderThanOrderingIdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_groups_older_than_ordering_id_error_mapper,
            request_options=request_options,
        )

    async def list_indices(
        self, x_amz_target: XAmzTargetListIndicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListIndicesErrorBody]:
        """Lists the Amazon Kendra indexes that you created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListIndices"),
            headers=[
                param[XAmzTargetListIndicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_indices_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Gets a list of tags associated with a resource. Indexes, FAQs, data sources, and other resources can have
        tags associated with them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def list_thesauri(
        self, x_amz_target: XAmzTargetListThesauriOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListThesauriErrorBody]:
        """Lists the thesauri for an index.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListThesauri"),
            headers=[
                param[XAmzTargetListThesauriOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_thesauri_error_mapper,
            request_options=request_options,
        )

    async def query(
        self, x_amz_target: XAmzTargetQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, QueryErrorBody]:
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
            error_mapper=query_error_mapper,
            request_options=request_options,
        )

    async def rescore(
        self, x_amz_target: XAmzTargetRescoreOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RescoreErrorBody]:
        """Rescores or re-ranks search results from a search service such as OpenSearch (self managed). You use the
        semantic search capabilities of Amazon Kendra Intelligent Ranking to improve the search service's results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#Rescore"),
            headers=[
                param[XAmzTargetRescoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=rescore_error_mapper,
            request_options=request_options,
        )

    async def retrieve(
        self, x_amz_target: XAmzTargetRetrieveOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RetrieveErrorBody]:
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
            error_mapper=retrieve_error_mapper,
            request_options=request_options,
        )

    async def submit_feedback(
        self, x_amz_target: XAmzTargetSubmitFeedbackOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, SubmitFeedbackErrorBody]:
        """Enables you to provide feedback to Amazon Kendra to improve the performance of your index. SubmitFeedback is
        currently not supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SubmitFeedback"),
            headers=[
                param[XAmzTargetSubmitFeedbackOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=submit_feedback_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds the specified tag to the specified index, FAQ, data source, or other resource. If the tag already
        exists, the existing value is replaced with the new value.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes a tag from an index, FAQ, data source, or other resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_query_suggestions_config(
        self,
        x_amz_target: XAmzTargetUpdateQuerySuggestionsConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateQuerySuggestionsConfigErrorBody]:
        """Updates the settings of query suggestions for an index. Amazon Kendra supports partial updates, so you only
        need to provide the fields you want to update. If an update is currently processing, you need to wait for the
        update to finish before making another update. Updates to query suggestions settings might not take effect right
        away. The time for your updated settings to take effect depends on the updates made and the number of search
        queries in your index. You can still enable/disable query suggestions at any time. UpdateQuerySuggestionsConfig
        is currently not supported in the Amazon Web Services GovCloud (US-West) region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateQuerySuggestionsConfig"),
            headers=[
                param[XAmzTargetUpdateQuerySuggestionsConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_query_suggestions_config_error_mapper,
            request_options=request_options,
        )
