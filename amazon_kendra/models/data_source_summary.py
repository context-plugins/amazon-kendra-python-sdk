from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_kendra_frontend_service_data_sources_api import StatusAwsKendraFrontendServiceDataSourcesApiOrStr
from .enums.type_data_source_summary import TypeDataSourceSummaryOrStr


class DataSourceSummary(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the data source."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier for the data source."""

    type_: Optional[TypeDataSourceSummaryOrStr] = Field(default=UNSET, alias="Type")
    """The type of the data source."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The Unix timestamp when the data source connector was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The Unix timestamp when the data source connector was last updated."""

    status: Optional[StatusAwsKendraFrontendServiceDataSourcesApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the data source. When the status is ACTIVE the data source is ready to use."""

    language_code: Optional[str] = Field(default=UNSET, alias="LanguageCode")
    """The code for a language. This shows a supported language for all documents in the data source. English is
    supported by default. For more information on supported languages, including their codes, see Adding documents in
    languages other than English."""


class DataSourceSummaryDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    type_: NotRequired[TypeDataSourceSummaryOrStr]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusAwsKendraFrontendServiceDataSourcesApiOrStr]
    language_code: NotRequired[str]
