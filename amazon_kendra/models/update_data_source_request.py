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


class UpdateDataSourceRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the data source connector you want to update."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A new name for the data source connector."""

    index_id: str = Field(alias="IndexId")
    """The identifier of the index used with the data source connector."""

    configuration: Optional[DataSourceConfiguration] = Field(default=UNSET, alias="Configuration")
    vpc_configuration: Optional[DataSourceVpcConfiguration] = Field(default=UNSET, alias="VpcConfiguration")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A new description for the data source connector."""

    schedule: Optional[str] = Field(default=UNSET, alias="Schedule")
    """The sync schedule you want to update for the data source connector."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of an IAM role with permission to access the data source and required resources.
    For more information, see IAM roles for Amazon Kendra."""

    language_code: Optional[str] = Field(default=UNSET, alias="LanguageCode")
    """The code for a language you want to update for the data source connector. This allows you to support a language
    for all documents when updating the data source. English is supported by default. For more information on supported
    languages, including their codes, see Adding documents in languages other than English."""

    custom_document_enrichment_configuration: Optional[CustomDocumentEnrichmentConfiguration] = Field(
        default=UNSET, alias="CustomDocumentEnrichmentConfiguration"
    )


class UpdateDataSourceRequestDict(TypedDict):
    id: str
    name: NotRequired[str]
    index_id: str
    configuration: NotRequired[DataSourceConfigurationDict]
    vpc_configuration: NotRequired[DataSourceVpcConfigurationDict]
    description: NotRequired[str]
    schedule: NotRequired[str]
    role_arn: NotRequired[str]
    language_code: NotRequired[str]
    custom_document_enrichment_configuration: NotRequired[CustomDocumentEnrichmentConfigurationDict]
