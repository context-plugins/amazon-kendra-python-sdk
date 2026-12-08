from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.edition_aws_kendra_frontend_service_operations_api import EditionAwsKendraFrontendServiceOperationsApiOrStr
from .enums.status_index_configuration_summary import StatusIndexConfigurationSummaryOrStr


class IndexConfigurationSummary(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the index."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """A identifier for the index. Use this to identify the index when you are using APIs such as Query, DescribeIndex,
    UpdateIndex, and DeleteIndex."""

    edition: Optional[EditionAwsKendraFrontendServiceOperationsApiOrStr] = Field(default=UNSET, alias="Edition")
    """Indicates whether the index is a Enterprise Edition index or a Developer Edition index."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The Unix timestamp when the index was created."""

    updated_at: RFC3339DateTime = Field(alias="UpdatedAt")
    """The Unix timestamp when the index was last updated."""

    status: StatusIndexConfigurationSummaryOrStr = Field(alias="Status")
    """The current status of the index. When the status is ACTIVE, the index is ready to search."""


class IndexConfigurationSummaryDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    edition: NotRequired[EditionAwsKendraFrontendServiceOperationsApiOrStr]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    status: StatusIndexConfigurationSummaryOrStr
