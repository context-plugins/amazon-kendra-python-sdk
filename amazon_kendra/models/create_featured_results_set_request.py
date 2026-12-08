from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_kendra_frontend_service_featured_results_set_api import (
    StatusAwsKendraFrontendServiceFeaturedResultsSetApiOrStr,
)
from .featured_document import FeaturedDocument, FeaturedDocumentDict
from .tag_model import TagModel, TagModelDict


class CreateFeaturedResultsSetRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index that you want to use for featuring results."""

    featured_results_set_name: str = Field(alias="FeaturedResultsSetName")
    """A name for the set of featured results."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the set of featured results."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A token that you provide to identify the request to create a set of featured results. Multiple calls to the
    CreateFeaturedResultsSet API with the same client token will create only one featured results set."""

    status: Optional[StatusAwsKendraFrontendServiceFeaturedResultsSetApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the set of featured results. When the value is ACTIVE, featured results are ready for use.
    You can still configure your settings before setting the status to ACTIVE. You can set the status to ACTIVE or
    INACTIVE using the UpdateFeaturedResultsSet API. The queries you specify for featured results must be unique per
    featured results set for each index, whether the status is ACTIVE or INACTIVE."""

    query_texts: Optional[list[str]] = Field(default=UNSET, alias="QueryTexts")
    """A list of queries for featuring results. For more information on the list of queries, see FeaturedResultsSet."""

    featured_documents: Optional[list[FeaturedDocument]] = Field(default=UNSET, alias="FeaturedDocuments")
    """A list of document IDs for the documents you want to feature at the top of the search results page. For more
    information on the list of documents, see FeaturedResultsSet."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs that identify or categorize the featured results set. You can also use tags to help
    control access to the featured results set. Tag keys and values can consist of Unicode letters, digits, white space,
    and any of the following symbols:_ . : / = + - @."""


class CreateFeaturedResultsSetRequestDict(TypedDict):
    index_id: str
    featured_results_set_name: str
    description: NotRequired[str]
    client_token: NotRequired[str]
    status: NotRequired[StatusAwsKendraFrontendServiceFeaturedResultsSetApiOrStr]
    query_texts: NotRequired[list[str]]
    featured_documents: NotRequired[list[FeaturedDocumentDict]]
    tags: NotRequired[list[TagModelDict]]
