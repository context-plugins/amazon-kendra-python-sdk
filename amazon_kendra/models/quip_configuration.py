from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict
from .data_source_vpc_configuration import DataSourceVpcConfiguration, DataSourceVpcConfigurationDict


class QuipConfiguration(SdkBaseModel):
    domain: str = Field(alias="Domain")
    """The Quip site domain. For example, https://quip-company.quipdomain.com/browse. The domain in this example is
    "quipdomain"."""

    secret_arn: str = Field(alias="SecretArn")
    """The Amazon Resource Name (ARN) of an Secrets Manager secret that contains the key-value pairs that are required
    to connect to your Quip. The secret must contain a JSON structure with the following keys: accessToken—The token
    created in Quip. For more information, see Using a Quip data source."""

    crawl_file_comments: Optional[bool] = Field(default=UNSET, alias="CrawlFileComments")
    """TRUE to index file comments."""

    crawl_chat_rooms: Optional[bool] = Field(default=UNSET, alias="CrawlChatRooms")
    """TRUE to index the contents of chat rooms."""

    crawl_attachments: Optional[bool] = Field(default=UNSET, alias="CrawlAttachments")
    """TRUE to index attachments."""

    folder_ids: Optional[list[str]] = Field(default=UNSET, alias="FolderIds")
    """The identifiers of the Quip folders you want to index. You can find the folder ID in your browser URL when you
    access your folder in Quip. For example, https://quip-company.quipdomain.com/zlLuOVNSarTL/folder-name. The folder ID
    in this example is "zlLuOVNSarTL"."""

    thread_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="ThreadFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of Quip threads to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to Quip fields. For more
    information, see Mapping data source fields. The Quip field names must exist in your Quip custom metadata."""

    message_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="MessageFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of Quip messages to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to Quip fields. For more
    information, see Mapping data source fields. The Quip field names must exist in your Quip custom metadata."""

    attachment_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="AttachmentFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of Quip attachments to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to Quip fields. For more
    information, see Mapping data source fields. The Quip field names must exist in your Quip custom metadata."""

    inclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="InclusionPatterns")
    """A list of regular expression patterns to include certain files in your Quip file system. Files that match the
    patterns are included in the index. Files that don't match the patterns are excluded from the index. If a file
    matches both an inclusion pattern and an exclusion pattern, the exclusion pattern takes precedence, and the file
    isn't included in the index."""

    exclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExclusionPatterns")
    """A list of regular expression patterns to exclude certain files in your Quip file system. Files that match the
    patterns are excluded from the index. Files that don’t match the patterns are included in the index. If a file
    matches both an inclusion pattern and an exclusion pattern, the exclusion pattern takes precedence, and the file
    isn't included in the index."""

    vpc_configuration: Optional[DataSourceVpcConfiguration] = Field(default=UNSET, alias="VpcConfiguration")


class QuipConfigurationDict(TypedDict):
    domain: str
    secret_arn: str
    crawl_file_comments: NotRequired[bool]
    crawl_chat_rooms: NotRequired[bool]
    crawl_attachments: NotRequired[bool]
    folder_ids: NotRequired[list[str]]
    thread_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    message_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    attachment_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    inclusion_patterns: NotRequired[list[str]]
    exclusion_patterns: NotRequired[list[str]]
    vpc_configuration: NotRequired[DataSourceVpcConfigurationDict]
