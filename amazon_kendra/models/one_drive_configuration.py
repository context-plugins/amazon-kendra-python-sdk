from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict
from .one_drive_users import OneDriveUsers, OneDriveUsersDict


class OneDriveConfiguration(SdkBaseModel):
    tenant_domain: str = Field(alias="TenantDomain")
    """The Azure Active Directory domain of the organization."""

    secret_arn: str = Field(alias="SecretArn")
    """The Amazon Resource Name (ARN) of an Secrets Managersecret that contains the user name and password to connect to
    OneDrive. The user name should be the application ID for the OneDrive application, and the password is the
    application key for the OneDrive application."""

    one_drive_users: OneDriveUsers = Field(alias="OneDriveUsers")
    inclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="InclusionPatterns")
    """A list of regular expression patterns to include certain documents in your OneDrive. Documents that match the
    patterns are included in the index. Documents that don't match the patterns are excluded from the index. If a
    document matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the document
    isn't included in the index. The pattern is applied to the file name."""

    exclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExclusionPatterns")
    """A list of regular expression patterns to exclude certain documents in your OneDrive. Documents that match the
    patterns are excluded from the index. Documents that don't match the patterns are included in the index. If a
    document matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the document
    isn't included in the index. The pattern is applied to the file name."""

    field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(default=UNSET, alias="FieldMappings")
    """A list of DataSourceToIndexFieldMapping objects that map OneDrive data source attributes or field names to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to OneDrive fields. For
    more information, see Mapping data source fields. The OneDrive data source field names must exist in your OneDrive
    custom metadata."""

    disable_local_groups: Optional[bool] = Field(default=UNSET, alias="DisableLocalGroups")
    """TRUE to disable local groups information."""


class OneDriveConfigurationDict(TypedDict):
    tenant_domain: str
    secret_arn: str
    one_drive_users: OneDriveUsersDict
    inclusion_patterns: NotRequired[list[str]]
    exclusion_patterns: NotRequired[list[str]]
    field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    disable_local_groups: NotRequired[bool]
