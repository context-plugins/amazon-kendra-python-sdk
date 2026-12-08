from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_update_featured_results_set_request import StatusUpdateFeaturedResultsSetRequestOrStr
from .featured_document import FeaturedDocument, FeaturedDocumentDict


class UpdateFeaturedResultsSetRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index used for featuring results."""

    featured_results_set_id: str = Field(alias="FeaturedResultsSetId")
    """The identifier of the set of featured results that you want to update."""

    featured_results_set_name: Optional[str] = Field(default=UNSET, alias="FeaturedResultsSetName")
    """A new name for the set of featured results."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A new description for the set of featured results."""

    status: Optional[StatusUpdateFeaturedResultsSetRequestOrStr] = Field(default=UNSET, alias="Status")
    """You can set the status to ACTIVE or INACTIVE. When the value is ACTIVE, featured results are ready for use. You
    can still configure your settings before setting the status to ACTIVE. The queries you specify for featured results
    must be unique per featured results set for each index, whether the status is ACTIVE or INACTIVE."""

    query_texts: Optional[list[str]] = Field(default=UNSET, alias="QueryTexts")
    """A list of queries for featuring results. For more information on the list of queries, see FeaturedResultsSet."""

    featured_documents: Optional[list[FeaturedDocument]] = Field(default=UNSET, alias="FeaturedDocuments")
    """A list of document IDs for the documents you want to feature at the top of the search results page. For more
    information on the list of featured documents, see FeaturedResultsSet."""


class UpdateFeaturedResultsSetRequestDict(TypedDict):
    index_id: str
    featured_results_set_id: str
    featured_results_set_name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusUpdateFeaturedResultsSetRequestOrStr]
    query_texts: NotRequired[list[str]]
    featured_documents: NotRequired[list[FeaturedDocumentDict]]
