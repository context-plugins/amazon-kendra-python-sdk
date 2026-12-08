from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict
from .data_source_vpc_configuration import DataSourceVpcConfiguration, DataSourceVpcConfigurationDict
from .enums.authentication_type_share_point_configuration import AuthenticationTypeSharePointConfigurationOrStr
from .enums.share_point_version import SharePointVersionOrStr
from .proxy_configuration import ProxyConfiguration, ProxyConfigurationDict
from .s3_path import S3Path, S3PathDict


class SharePointConfiguration(SdkBaseModel):
    share_point_version: SharePointVersionOrStr = Field(alias="SharePointVersion")
    """The version of Microsoft SharePoint that you use."""

    urls: list[str] = Field(alias="Urls")
    """The Microsoft SharePoint site URLs for the documents you want to index."""

    secret_arn: str = Field(alias="SecretArn")
    """The Amazon Resource Name (ARN) of an Secrets Manager secret that contains the user name and password required to
    connect to the SharePoint instance. For more information, see Microsoft SharePoint."""

    crawl_attachments: Optional[bool] = Field(default=UNSET, alias="CrawlAttachments")
    """TRUE to index document attachments."""

    use_change_log: Optional[bool] = Field(default=UNSET, alias="UseChangeLog")
    """TRUE to use the SharePoint change log to determine which documents require updating in the index. Depending on
    the change log's size, it may take longer for Amazon Kendra to use the change log than to scan all of your documents
    in SharePoint."""

    inclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="InclusionPatterns")
    """A list of regular expression patterns to include certain documents in your SharePoint. Documents that match the
    patterns are included in the index. Documents that don't match the patterns are excluded from the index. If a
    document matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the document
    isn't included in the index. The regex applies to the display URL of the SharePoint document."""

    exclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExclusionPatterns")
    """A list of regular expression patterns to exclude certain documents in your SharePoint. Documents that match the
    patterns are excluded from the index. Documents that don't match the patterns are included in the index. If a
    document matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the document
    isn't included in the index. The regex applies to the display URL of the SharePoint document."""

    vpc_configuration: Optional[DataSourceVpcConfiguration] = Field(default=UNSET, alias="VpcConfiguration")
    field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(default=UNSET, alias="FieldMappings")
    """A list of DataSourceToIndexFieldMapping objects that map SharePoint data source attributes or field names to
    Amazon Kendra index field names. To create custom fields, use the UpdateIndex API before you map to SharePoint
    fields. For more information, see Mapping data source fields. The SharePoint data source field names must exist in
    your SharePoint custom metadata."""

    document_title_field_name: Optional[str] = Field(default=UNSET, alias="DocumentTitleFieldName")
    """The Microsoft SharePoint attribute field that contains the title of the document."""

    disable_local_groups: Optional[bool] = Field(default=UNSET, alias="DisableLocalGroups")
    """TRUE to disable local groups information."""

    ssl_certificate_s3_path: Optional[S3Path] = Field(default=UNSET, alias="SslCertificateS3Path")
    authentication_type: Optional[AuthenticationTypeSharePointConfigurationOrStr] = Field(
        default=UNSET, alias="AuthenticationType"
    )
    """Whether you want to connect to SharePoint Online using basic authentication of user name and password, or OAuth
    authentication of user name, password, client ID, and client secret, or AD App-only authentication of client
    secret."""

    proxy_configuration: Optional[ProxyConfiguration] = Field(default=UNSET, alias="ProxyConfiguration")


class SharePointConfigurationDict(TypedDict):
    share_point_version: SharePointVersionOrStr
    urls: list[str]
    secret_arn: str
    crawl_attachments: NotRequired[bool]
    use_change_log: NotRequired[bool]
    inclusion_patterns: NotRequired[list[str]]
    exclusion_patterns: NotRequired[list[str]]
    vpc_configuration: NotRequired[DataSourceVpcConfigurationDict]
    field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    document_title_field_name: NotRequired[str]
    disable_local_groups: NotRequired[bool]
    ssl_certificate_s3_path: NotRequired[S3PathDict]
    authentication_type: NotRequired[AuthenticationTypeSharePointConfigurationOrStr]
    proxy_configuration: NotRequired[ProxyConfigurationDict]
