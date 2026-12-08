from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .custom_document_enrichment_configuration import (
    CustomDocumentEnrichmentConfiguration,
    CustomDocumentEnrichmentConfigurationDict,
)
from .data_source_configuration import DataSourceConfiguration, DataSourceConfigurationDict
from .data_source_vpc_configuration import DataSourceVpcConfiguration, DataSourceVpcConfigurationDict
from .enums.status_describe_data_source_response import StatusDescribeDataSourceResponseOrStr
from .enums.type_describe_data_source_response import TypeDescribeDataSourceResponseOrStr


class DescribeDataSourceResponse(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the data source connector."""

    index_id: Optional[str] = Field(default=UNSET, alias="IndexId")
    """The identifier of the index used with the data source connector."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name for the data source connector."""

    type_: Optional[TypeDescribeDataSourceResponseOrStr] = Field(default=UNSET, alias="Type")
    """The type of the data source. For example, SHAREPOINT."""

    configuration: Optional[DataSourceConfiguration] = Field(default=UNSET, alias="Configuration")
    vpc_configuration: Optional[DataSourceVpcConfiguration] = Field(default=UNSET, alias="VpcConfiguration")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The Unix timestamp when the data source connector was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The Unix timestamp when the data source connector was last updated."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the data source connector."""

    status: Optional[StatusDescribeDataSourceResponseOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the data source connector. When the status is ACTIVE the data source is ready to use. When
    the status is FAILED, the ErrorMessage field contains the reason that the data source failed."""

    schedule: Optional[str] = Field(default=UNSET, alias="Schedule")
    """The schedule for Amazon Kendra to update the index."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role with permission to access the data source and required
    resources."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """When the Status field value is FAILED, the ErrorMessage field contains a description of the error that caused the
    data source to fail."""

    language_code: Optional[str] = Field(default=UNSET, alias="LanguageCode")
    """The code for a language. This shows a supported language for all documents in the data source. English is
    supported by default. For more information on supported languages, including their codes, see Adding documents in
    languages other than English."""

    custom_document_enrichment_configuration: Optional[CustomDocumentEnrichmentConfiguration] = Field(
        default=UNSET, alias="CustomDocumentEnrichmentConfiguration"
    )


class DescribeDataSourceResponseDict(TypedDict):
    id: NotRequired[str]
    index_id: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeDescribeDataSourceResponseOrStr]
    configuration: NotRequired[DataSourceConfigurationDict]
    vpc_configuration: NotRequired[DataSourceVpcConfigurationDict]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    status: NotRequired[StatusDescribeDataSourceResponseOrStr]
    schedule: NotRequired[str]
    role_arn: NotRequired[str]
    error_message: NotRequired[str]
    language_code: NotRequired[str]
    custom_document_enrichment_configuration: NotRequired[CustomDocumentEnrichmentConfigurationDict]
