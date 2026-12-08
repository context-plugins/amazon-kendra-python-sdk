from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_kendra_frontend_service_principal_mapping_api import (
    StatusAwsKendraFrontendServicePrincipalMappingApiOrStr,
)


class GroupOrderingIdSummary(SdkBaseModel):
    status: Optional[StatusAwsKendraFrontendServicePrincipalMappingApiOrStr] = Field(default=UNSET, alias="Status")
    """The current processing status of actions for mapping users to their groups. The status can be either PROCESSING,
    SUCCEEDED, DELETING, DELETED, or FAILED."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The Unix timestamp when an action was last updated. An action can be a PUT or DELETE action for mapping users to
    their groups."""

    received_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReceivedAt")
    """The Unix timestamp when an action was received by Amazon Kendra. An action can be a PUT or DELETE action for
    mapping users to their groups."""

    ordering_id: Optional[int] = Field(default=UNSET, alias="OrderingId")
    """The order in which actions should complete processing. An action can be a PUT or DELETE action for mapping users
    to their groups."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="FailureReason")
    """The reason an action could not be processed. An action can be a PUT or DELETE action for mapping users to their
    groups."""


class GroupOrderingIdSummaryDict(TypedDict):
    status: NotRequired[StatusAwsKendraFrontendServicePrincipalMappingApiOrStr]
    last_updated_at: NotRequired[RFC3339DateTime]
    received_at: NotRequired[RFC3339DateTime]
    ordering_id: NotRequired[int]
    failure_reason: NotRequired[str]
