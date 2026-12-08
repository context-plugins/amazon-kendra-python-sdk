from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_document_enrichment_configuration import (
    CustomDocumentEnrichmentConfiguration,
    CustomDocumentEnrichmentConfigurationDict,
)
from .data_source_configuration import DataSourceConfiguration, DataSourceConfigurationDict
from .data_source_vpc_configuration import DataSourceVpcConfiguration, DataSourceVpcConfigurationDict
from .enums.type_aws_kendra_frontend_service_data_sources_api import TypeAwsKendraFrontendServiceDataSourcesApiOrStr
from .tag_model import TagModel, TagModelDict


class CreateDataSourceRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """A name for the data source connector."""

    index_id: str = Field(alias="IndexId")
    """The identifier of the index you want to use with the data source connector."""

    type_: TypeAwsKendraFrontendServiceDataSourcesApiOrStr = Field(alias="Type")
    """The type of data source repository. For example, SHAREPOINT."""

    configuration: Optional[DataSourceConfiguration] = Field(default=UNSET, alias="Configuration")
    vpc_configuration: Optional[DataSourceVpcConfiguration] = Field(default=UNSET, alias="VpcConfiguration")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the data source connector."""

    schedule: Optional[str] = Field(default=UNSET, alias="Schedule")
    """Sets the frequency for Amazon Kendra to check the documents in your data source repository and update the index.
    If you don't set a schedule Amazon Kendra will not periodically update the index. You can call the
    StartDataSourceSyncJob API to update the index. Specify a cron- format schedule string or an empty string to
    indicate that the index is updated on demand. You can't specify the Schedule parameter when the Type parameter is
    set to CUSTOM. If you do, you receive a ValidationException exception."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of an IAM role with permission to access the data source and required resources.
    For more information, see IAM access roles for Amazon Kendra.. You can't specify the RoleArn parameter when the Type
    parameter is set to CUSTOM. If you do, you receive a ValidationException exception. The RoleArn parameter is
    required for all other data sources."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs that identify or categorize the data source connector. You can also use tags to help
    control access to the data source connector. Tag keys and values can consist of Unicode letters, digits, white
    space, and any of the following symbols: _ . : / = + - @."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A token that you provide to identify the request to create a data source connector. Multiple calls to the
    CreateDataSource API with the same client token will create only one data source connector."""

    language_code: Optional[str] = Field(default=UNSET, alias="LanguageCode")
    """The code for a language. This allows you to support a language for all documents when creating the data source
    connector. English is supported by default. For more information on supported languages, including their codes, see
    Adding documents in languages other than English."""

    custom_document_enrichment_configuration: Optional[CustomDocumentEnrichmentConfiguration] = Field(
        default=UNSET, alias="CustomDocumentEnrichmentConfiguration"
    )


class CreateDataSourceRequestDict(TypedDict):
    name: str
    index_id: str
    type_: TypeAwsKendraFrontendServiceDataSourcesApiOrStr
    configuration: NotRequired[DataSourceConfigurationDict]
    vpc_configuration: NotRequired[DataSourceVpcConfigurationDict]
    description: NotRequired[str]
    schedule: NotRequired[str]
    role_arn: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    client_token: NotRequired[str]
    language_code: NotRequired[str]
    custom_document_enrichment_configuration: NotRequired[CustomDocumentEnrichmentConfigurationDict]
