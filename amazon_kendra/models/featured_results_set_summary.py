from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_kendra_frontend_service_featured_results_set_api import (
    StatusAwsKendraFrontendServiceFeaturedResultsSetApiOrStr,
)


class FeaturedResultsSetSummary(SdkBaseModel):
    featured_results_set_id: Optional[str] = Field(default=UNSET, alias="FeaturedResultsSetId")
    """The identifier of the set of featured results."""

    featured_results_set_name: Optional[str] = Field(default=UNSET, alias="FeaturedResultsSetName")
    """The name for the set of featured results."""

    status: Optional[StatusAwsKendraFrontendServiceFeaturedResultsSetApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the set of featured results. When the value is ACTIVE, featured results are ready for use.
    You can still configure your settings before setting the status to ACTIVE. You can set the status to ACTIVE or
    INACTIVE using the UpdateFeaturedResultsSet API. The queries you specify for featured results must be unique per
    featured results set for each index, whether the status is ACTIVE or INACTIVE."""

    last_updated_timestamp: Optional[int] = Field(default=UNSET, alias="LastUpdatedTimestamp")
    """The Unix timestamp when the set of featured results was last updated."""

    creation_timestamp: Optional[int] = Field(default=UNSET, alias="CreationTimestamp")
    """The Unix timestamp when the set of featured results was created."""


class FeaturedResultsSetSummaryDict(TypedDict):
    featured_results_set_id: NotRequired[str]
    featured_results_set_name: NotRequired[str]
    status: NotRequired[StatusAwsKendraFrontendServiceFeaturedResultsSetApiOrStr]
    last_updated_timestamp: NotRequired[int]
    creation_timestamp: NotRequired[int]
