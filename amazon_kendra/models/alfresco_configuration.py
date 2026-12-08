from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict
from .data_source_vpc_configuration import DataSourceVpcConfiguration, DataSourceVpcConfigurationDict
from .enums.entity_filter import EntityFilterOrStr
from .s3_path import S3Path, S3PathDict


class AlfrescoConfiguration(SdkBaseModel):
    site_url: str = Field(alias="SiteUrl")
    """The URL of the Alfresco site. For example, https://hostname:8080."""

    site_id: str = Field(alias="SiteId")
    """The identifier of the Alfresco site. For example, my-site."""

    secret_arn: str = Field(alias="SecretArn")
    """The Amazon Resource Name (ARN) of an Secrets Manager secret that contains the key-value pairs required to connect
    to your Alfresco data source. The secret must contain a JSON structure with the following keys: username—The user
    name of the Alfresco account. password—The password of the Alfresco account."""

    ssl_certificate_s3_path: S3Path = Field(alias="SslCertificateS3Path")
    crawl_system_folders: Optional[bool] = Field(default=UNSET, alias="CrawlSystemFolders")
    """TRUE to index shared files."""

    crawl_comments: Optional[bool] = Field(default=UNSET, alias="CrawlComments")
    """TRUE to index comments of blogs and other content."""

    entity_filter: Optional[list[EntityFilterOrStr]] = Field(default=UNSET, alias="EntityFilter")
    """Specify whether to index document libraries, wikis, or blogs. You can specify one or more of these options."""

    document_library_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="DocumentLibraryFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of Alfresco document libraries
    to Amazon Kendra index field names. To create custom fields, use the UpdateIndex API before you map to Alfresco
    fields. For more information, see Mapping data source fields. The Alfresco data source field names must exist in
    your Alfresco custom metadata."""

    blog_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(default=UNSET, alias="BlogFieldMappings")
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of Alfresco blogs to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to Alfresco fields. For
    more information, see Mapping data source fields. The Alfresco data source field names must exist in your Alfresco
    custom metadata."""

    wiki_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(default=UNSET, alias="WikiFieldMappings")
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of Alfresco wikis to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to Alfresco fields. For
    more information, see Mapping data source fields. The Alfresco data source field names must exist in your Alfresco
    custom metadata."""

    inclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="InclusionPatterns")
    """A list of regular expression patterns to include certain files in your Alfresco data source. Files that match the
    patterns are included in the index. Files that don't match the patterns are excluded from the index. If a file
    matches both an inclusion pattern and an exclusion pattern, the exclusion pattern takes precedence and the file
    isn't included in the index."""

    exclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExclusionPatterns")
    """A list of regular expression patterns to exclude certain files in your Alfresco data source. Files that match the
    patterns are excluded from the index. Files that don't match the patterns are included in the index. If a file
    matches both an inclusion pattern and an exclusion pattern, the exclusion pattern takes precedence and the file
    isn't included in the index."""

    vpc_configuration: Optional[DataSourceVpcConfiguration] = Field(default=UNSET, alias="VpcConfiguration")


class AlfrescoConfigurationDict(TypedDict):
    site_url: str
    site_id: str
    secret_arn: str
    ssl_certificate_s3_path: S3PathDict
    crawl_system_folders: NotRequired[bool]
    crawl_comments: NotRequired[bool]
    entity_filter: NotRequired[list[EntityFilterOrStr]]
    document_library_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    blog_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    wiki_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    inclusion_patterns: NotRequired[list[str]]
    exclusion_patterns: NotRequired[list[str]]
    vpc_configuration: NotRequired[DataSourceVpcConfigurationDict]
