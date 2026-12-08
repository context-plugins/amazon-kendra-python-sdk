from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_kendra_frontend_service_featured_results_set_api import (
    StatusAwsKendraFrontendServiceFeaturedResultsSetApiOrStr,
)
from .featured_document_missing import FeaturedDocumentMissing, FeaturedDocumentMissingDict
from .featured_document_with_metadata import FeaturedDocumentWithMetadata, FeaturedDocumentWithMetadataDict


class DescribeFeaturedResultsSetResponse(SdkBaseModel):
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
    """The list of queries for featuring results. For more information on the list of queries, see
    FeaturedResultsSet."""

    featured_documents_with_metadata: Optional[list[FeaturedDocumentWithMetadata]] = Field(
        default=UNSET, alias="FeaturedDocumentsWithMetadata"
    )
    """The list of document IDs for the documents you want to feature with their metadata information. For more
    information on the list of featured documents, see FeaturedResultsSet."""

    featured_documents_missing: Optional[list[FeaturedDocumentMissing]] = Field(
        default=UNSET, alias="FeaturedDocumentsMissing"
    )
    """The list of document IDs that don't exist but you have specified as featured documents. Amazon Kendra cannot
    feature these documents if they don't exist in the index. You can check the status of a document and its ID or check
    for documents with status errors using the BatchGetDocumentStatus API."""

    last_updated_timestamp: Optional[int] = Field(default=UNSET, alias="LastUpdatedTimestamp")
    """The timestamp when the set of featured results was last updated."""

    creation_timestamp: Optional[int] = Field(default=UNSET, alias="CreationTimestamp")
    """The Unix timestamp when the set of the featured results was created."""


class DescribeFeaturedResultsSetResponseDict(TypedDict):
    featured_results_set_id: NotRequired[str]
    featured_results_set_name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusAwsKendraFrontendServiceFeaturedResultsSetApiOrStr]
    query_texts: NotRequired[list[str]]
    featured_documents_with_metadata: NotRequired[list[FeaturedDocumentWithMetadataDict]]
    featured_documents_missing: NotRequired[list[FeaturedDocumentMissingDict]]
    last_updated_timestamp: NotRequired[int]
    creation_timestamp: NotRequired[int]
