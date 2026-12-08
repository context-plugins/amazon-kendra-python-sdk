from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_filter import AttributeFilter, AttributeFilterDict
from .document_relevance_configuration import DocumentRelevanceConfiguration, DocumentRelevanceConfigurationDict
from .user_context import UserContext, UserContextDict


class RetrieveRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index to retrieve relevant passages for the search."""

    query_text: str = Field(alias="QueryText")
    """The input query text to retrieve relevant passages for the search. Amazon Kendra truncates queries at 30 token
    words, which excludes punctuation and stop words. Truncation still applies if you use Boolean or more advanced,
    complex queries. For example, Timeoff AND October AND Category:HR is counted as 3 tokens: timeoff, october, hr. For
    more information, see Searching with advanced query syntax in the Amazon Kendra Developer Guide."""

    attribute_filter: Optional[AttributeFilter] = Field(default=UNSET, alias="AttributeFilter")
    requested_document_attributes: Optional[list[str]] = Field(default=UNSET, alias="RequestedDocumentAttributes")
    """A list of document fields/attributes to include in the response. You can limit the response to include certain
    document fields. By default, all document fields are included in the response."""

    document_relevance_override_configurations: Optional[list[DocumentRelevanceConfiguration]] = Field(
        default=UNSET, alias="DocumentRelevanceOverrideConfigurations"
    )
    """Overrides relevance tuning configurations of fields/attributes set at the index level. If you use this API to
    override the relevance tuning configured at the index level, but there is no relevance tuning configured at the
    index level, then Amazon Kendra does not apply any relevance tuning. If there is relevance tuning configured for
    fields at the index level, and you use this API to override only some of these fields, then for the fields you did
    not override, the importance is set to 1."""

    page_number: Optional[int] = Field(default=UNSET, alias="PageNumber")
    """Retrieved relevant passages are returned in pages the size of the PageSize parameter. By default, Amazon Kendra
    returns the first page of results. Use this parameter to get result pages after the first one."""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """Sets the number of retrieved relevant passages that are returned in each page of results. The default page size
    is 10. The maximum number of results returned is 100. If you ask for more than 100 results, only 100 are
    returned."""

    user_context: Optional[UserContext] = Field(default=UNSET, alias="UserContext")


class RetrieveRequestDict(TypedDict):
    index_id: str
    query_text: str
    attribute_filter: NotRequired[AttributeFilterDict]
    requested_document_attributes: NotRequired[list[str]]
    document_relevance_override_configurations: NotRequired[list[DocumentRelevanceConfigurationDict]]
    page_number: NotRequired[int]
    page_size: NotRequired[int]
    user_context: NotRequired[UserContextDict]
