from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict
from .data_source_vpc_configuration import DataSourceVpcConfiguration, DataSourceVpcConfigurationDict


class BoxConfiguration(SdkBaseModel):
    enterprise_id: str = Field(alias="EnterpriseId")
    """The identifier of the Box Enterprise platform. You can find the enterprise ID in the Box Developer Console
    settings or when you create an app in Box and download your authentication credentials. For example, 801234567."""

    secret_arn: str = Field(alias="SecretArn")
    """The Amazon Resource Name (ARN) of an Secrets Manager secret that contains the key-value pairs required to connect
    to your Box platform. The secret must contain a JSON structure with the following keys: clientID—The identifier of
    the client OAuth 2.0 authentication application created in Box. clientSecret—A set of characters known only to the
    OAuth 2.0 authentication application created in Box. publicKeyId—The identifier of the public key contained within
    an identity certificate. privateKey—A set of characters that make up an encryption key. passphrase—A set of
    characters that act like a passwo"""

    use_change_log: Optional[bool] = Field(default=UNSET, alias="UseChangeLog")
    """TRUE to use the Slack change log to determine which documents require updating in the index. Depending on the
    data source change log's size, it may take longer for Amazon Kendra to use the change log than to scan all of your
    documents."""

    crawl_comments: Optional[bool] = Field(default=UNSET, alias="CrawlComments")
    """TRUE to index comments."""

    crawl_tasks: Optional[bool] = Field(default=UNSET, alias="CrawlTasks")
    """TRUE to index the contents of tasks."""

    crawl_web_links: Optional[bool] = Field(default=UNSET, alias="CrawlWebLinks")
    """TRUE to index web links."""

    file_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(default=UNSET, alias="FileFieldMappings")
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of Box files to Amazon Kendra
    index field names. To create custom fields, use the UpdateIndex API before you map to Box fields. For more
    information, see Mapping data source fields. The Box field names must exist in your Box custom metadata."""

    task_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(default=UNSET, alias="TaskFieldMappings")
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of Box tasks to Amazon Kendra
    index field names. To create custom fields, use the UpdateIndex API before you map to Box fields. For more
    information, see Mapping data source fields. The Box field names must exist in your Box custom metadata."""

    comment_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="CommentFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of Box comments to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to Box fields. For more
    information, see Mapping data source fields. The Box field names must exist in your Box custom metadata."""

    web_link_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="WebLinkFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of Box web links to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to Box fields. For more
    information, see Mapping data source fields. The Box field names must exist in your Box custom metadata."""

    inclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="InclusionPatterns")
    """A list of regular expression patterns to include certain files and folders in your Box platform. Files and
    folders that match the patterns are included in the index. Files and folders that don't match the patterns are
    excluded from the index. If a file or folder matches both an inclusion and exclusion pattern, the exclusion pattern
    takes precedence and the file or folder isn't included in the index."""

    exclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExclusionPatterns")
    """A list of regular expression patterns to exclude certain files and folders from your Box platform. Files and
    folders that match the patterns are excluded from the index.Files and folders that don't match the patterns are
    included in the index. If a file or folder matches both an inclusion and exclusion pattern, the exclusion pattern
    takes precedence and the file or folder isn't included in the index."""

    vpc_configuration: Optional[DataSourceVpcConfiguration] = Field(default=UNSET, alias="VpcConfiguration")


class BoxConfigurationDict(TypedDict):
    enterprise_id: str
    secret_arn: str
    use_change_log: NotRequired[bool]
    crawl_comments: NotRequired[bool]
    crawl_tasks: NotRequired[bool]
    crawl_web_links: NotRequired[bool]
    file_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    task_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    comment_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    web_link_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    inclusion_patterns: NotRequired[list[str]]
    exclusion_patterns: NotRequired[list[str]]
    vpc_configuration: NotRequired[DataSourceVpcConfigurationDict]
