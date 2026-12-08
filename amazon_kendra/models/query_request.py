from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_filter import AttributeFilter, AttributeFilterDict
from .collapse_configuration import CollapseConfiguration, CollapseConfigurationDict
from .document_relevance_configuration import DocumentRelevanceConfiguration, DocumentRelevanceConfigurationDict
from .enums.query_result_type_filter import QueryResultTypeFilterOrStr
from .facet import Facet, FacetDict
from .sorting_configuration import SortingConfiguration, SortingConfigurationDict
from .spell_correction_configuration import SpellCorrectionConfiguration, SpellCorrectionConfigurationDict
from .user_context import UserContext, UserContextDict


class QueryRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index for the search."""

    query_text: Optional[str] = Field(default=UNSET, alias="QueryText")
    """The input query text for the search. Amazon Kendra truncates queries at 30 token words, which excludes
    punctuation and stop words. Truncation still applies if you use Boolean or more advanced, complex queries. For
    example, Timeoff AND October AND Category:HR is counted as 3 tokens: timeoff, october, hr. For more information, see
    Searching with advanced query syntax in the Amazon Kendra Developer Guide."""

    attribute_filter: Optional[AttributeFilter] = Field(default=UNSET, alias="AttributeFilter")
    facets: Optional[list[Facet]] = Field(default=UNSET, alias="Facets")
    """An array of documents fields/attributes for faceted search. Amazon Kendra returns a count for each field key
    specified. This helps your users narrow their search."""

    requested_document_attributes: Optional[list[str]] = Field(default=UNSET, alias="RequestedDocumentAttributes")
    """An array of document fields/attributes to include in the response. You can limit the response to include certain
    document fields. By default, all document attributes are included in the response."""

    query_result_type_filter: Optional[QueryResultTypeFilterOrStr] = Field(default=UNSET, alias="QueryResultTypeFilter")
    """Sets the type of query result or response. Only results for the specified type are returned."""

    document_relevance_override_configurations: Optional[list[DocumentRelevanceConfiguration]] = Field(
        default=UNSET, alias="DocumentRelevanceOverrideConfigurations"
    )
    """Overrides relevance tuning configurations of fields/attributes set at the index level. If you use this API to
    override the relevance tuning configured at the index level, but there is no relevance tuning configured at the
    index level, then Amazon Kendra does not apply any relevance tuning. If there is relevance tuning configured for
    fields at the index level, and you use this API to override only some of these fields, then for the fields you did
    not override, the importance is set to 1."""

    page_number: Optional[int] = Field(default=UNSET, alias="PageNumber")
    """Query results are returned in pages the size of the PageSize parameter. By default, Amazon Kendra returns the
    first page of results. Use this parameter to get result pages after the first one."""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """Sets the number of results that are returned in each page of results. The default page size is 10. The maximum
    number of results returned is 100. If you ask for more than 100 results, only 100 are returned."""

    sorting_configuration: Optional[SortingConfiguration] = Field(default=UNSET, alias="SortingConfiguration")
    sorting_configurations: Optional[list[SortingConfiguration]] = Field(default=UNSET, alias="SortingConfigurations")
    """Provides configuration information to determine how the results of a query are sorted. You can set upto 3 fields
    that Amazon Kendra should sort the results on, and specify whether the results should be sorted in ascending or
    descending order. The sort field quota can be increased. If you don't provide a sorting configuration, the results
    are sorted by the relevance that Amazon Kendra determines for the result. In the case of ties in sorting the
    results, the results are sorted by relevance."""

    user_context: Optional[UserContext] = Field(default=UNSET, alias="UserContext")
    visitor_id: Optional[str] = Field(default=UNSET, alias="VisitorId")
    """Provides an identifier for a specific user. The VisitorId should be a unique identifier, such as a GUID. Don't
    use personally identifiable information, such as the user's email address, as the VisitorId."""

    spell_correction_configuration: Optional[SpellCorrectionConfiguration] = Field(
        default=UNSET, alias="SpellCorrectionConfiguration"
    )
    collapse_configuration: Optional[CollapseConfiguration] = Field(default=UNSET, alias="CollapseConfiguration")


class QueryRequestDict(TypedDict):
    index_id: str
    query_text: NotRequired[str]
    attribute_filter: NotRequired[AttributeFilterDict]
    facets: NotRequired[list[FacetDict]]
    requested_document_attributes: NotRequired[list[str]]
    query_result_type_filter: NotRequired[QueryResultTypeFilterOrStr]
    document_relevance_override_configurations: NotRequired[list[DocumentRelevanceConfigurationDict]]
    page_number: NotRequired[int]
    page_size: NotRequired[int]
    sorting_configuration: NotRequired[SortingConfigurationDict]
    sorting_configurations: NotRequired[list[SortingConfigurationDict]]
    user_context: NotRequired[UserContextDict]
    visitor_id: NotRequired[str]
    spell_correction_configuration: NotRequired[SpellCorrectionConfigurationDict]
    collapse_configuration: NotRequired[CollapseConfigurationDict]
