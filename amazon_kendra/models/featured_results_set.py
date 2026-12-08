from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_kendra_frontend_service_featured_results_set_api import (
    StatusAwsKendraFrontendServiceFeaturedResultsSetApiOrStr,
)
from .featured_document import FeaturedDocument, FeaturedDocumentDict


class FeaturedResultsSet(SdkBaseModel):
    featured_results_set_id: Optional[str] = Field(default=UNSET, alias="FeaturedResultsSetId")
    """The identifier of the set of featured results."""

    featured_results_set_name: Optional[str] = Field(default=UNSET, alias="FeaturedResultsSetName")
    """The name for the set of featured results."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the set of featured results."""

    status: Optional[StatusAwsKendraFrontendServiceFeaturedResultsSetApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the set of featured results. When the value is ACTIVE, featured results are ready for use.
    You can still configure your settings before setting the status to ACTIVE. You can set the status to ACTIVE or
    INACTIVE using the UpdateFeaturedResultsSet API. The queries you specify for featured results must be unique per
    featured results set for each index, whether the status is ACTIVE or INACTIVE."""

    query_texts: Optional[list[str]] = Field(default=UNSET, alias="QueryTexts")
    """The list of queries for featuring results. Specific queries are mapped to specific documents for featuring in the
    results. If a query contains an exact match, then one or more specific documents are featured in the results. The
    exact match applies to the full query. For example, if you only specify 'Kendra', queries such as 'How does kendra
    semantically rank results?' will not render the featured results. Featured results are designed for specific
    queries, rather than queries that are too broad in scope."""

    featured_documents: Optional[list[FeaturedDocument]] = Field(default=UNSET, alias="FeaturedDocuments")
    """The list of document IDs for the documents you want to feature at the top of the search results page. You can use
    the Query API to search for specific documents with their document IDs included in the result items, or you can use
    the console. You can add up to four featured documents. You can request to increase this limit by contacting
    Support. Specific queries are mapped to specific documents for featuring in the results. If a query contains an
    exact match, then one or more specific documents are featured in the results. The exact match applies to the full
    query. For example, if you only spe"""

    last_updated_timestamp: Optional[int] = Field(default=UNSET, alias="LastUpdatedTimestamp")
    """The Unix timestamp when the set of featured results was last updated."""

    creation_timestamp: Optional[int] = Field(default=UNSET, alias="CreationTimestamp")
    """The Unix timestamp when the set of featured results was created."""


class FeaturedResultsSetDict(TypedDict):
    featured_results_set_id: NotRequired[str]
    featured_results_set_name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusAwsKendraFrontendServiceFeaturedResultsSetApiOrStr]
    query_texts: NotRequired[list[str]]
    featured_documents: NotRequired[list[FeaturedDocumentDict]]
    last_updated_timestamp: NotRequired[int]
    creation_timestamp: NotRequired[int]
