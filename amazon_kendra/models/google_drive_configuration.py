from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict


class GoogleDriveConfiguration(SdkBaseModel):
    secret_arn: str = Field(alias="SecretArn")
    """The Amazon Resource Name (ARN) of a Secrets Managersecret that contains the credentials required to connect to
    Google Drive. For more information, see Using a Google Workspace Drive data source."""

    inclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="InclusionPatterns")
    """A list of regular expression patterns to include certain items in your Google Drive, including shared drives and
    users' My Drives. Items that match the patterns are included in the index. Items that don't match the patterns are
    excluded from the index. If an item matches both an inclusion and exclusion pattern, the exclusion pattern takes
    precedence and the item isn't included in the index."""

    exclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExclusionPatterns")
    """A list of regular expression patterns to exclude certain items in your Google Drive, including shared drives and
    users' My Drives. Items that match the patterns are excluded from the index. Items that don't match the patterns are
    included in the index. If an item matches both an inclusion and exclusion pattern, the exclusion pattern takes
    precedence and the item isn't included in the index."""

    field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(default=UNSET, alias="FieldMappings")
    """Maps Google Drive data source attributes or field names to Amazon Kendra index field names. To create custom
    fields, use the UpdateIndex API before you map to Google Drive fields. For more information, see Mapping data source
    fields. The Google Drive data source field names must exist in your Google Drive custom metadata."""

    exclude_mime_types: Optional[list[str]] = Field(default=UNSET, alias="ExcludeMimeTypes")
    """A list of MIME types to exclude from the index. All documents matching the specified MIME type are excluded. For
    a list of MIME types, see Using a Google Workspace Drive data source."""

    exclude_user_accounts: Optional[list[str]] = Field(default=UNSET, alias="ExcludeUserAccounts")
    """A list of email addresses of the users. Documents owned by these users are excluded from the index. Documents
    shared with excluded users are indexed unless they are excluded in another way."""

    exclude_shared_drives: Optional[list[str]] = Field(default=UNSET, alias="ExcludeSharedDrives")
    """A list of identifiers or shared drives to exclude from the index. All files and folders stored on the shared
    drive are excluded."""


class GoogleDriveConfigurationDict(TypedDict):
    secret_arn: str
    inclusion_patterns: NotRequired[list[str]]
    exclusion_patterns: NotRequired[list[str]]
    field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    exclude_mime_types: NotRequired[list[str]]
    exclude_user_accounts: NotRequired[list[str]]
    exclude_shared_drives: NotRequired[list[str]]
