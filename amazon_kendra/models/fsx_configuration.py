from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict
from .data_source_vpc_configuration import DataSourceVpcConfiguration, DataSourceVpcConfigurationDict


class FsxConfiguration(SdkBaseModel):
    file_system_id: str = Field(alias="FileSystemId")
    """The identifier of the Amazon FSx file system. You can find your file system ID on the file system dashboard in
    the Amazon FSx console. For information on how to create a file system in Amazon FSx console, using Windows File
    Server as an example, see Amazon FSx Getting started guide."""

    file_system_type: Literal["WINDOWS"] = Field(default="WINDOWS", alias="FileSystemType")
    """The Amazon FSx file system type. Windows is currently the only supported type."""

    vpc_configuration: DataSourceVpcConfiguration = Field(alias="VpcConfiguration")
    secret_arn: Optional[str] = Field(default=UNSET, alias="SecretArn")
    """The Amazon Resource Name (ARN) of an Secrets Manager secret that contains the key-value pairs required to connect
    to your Amazon FSx file system. Windows is currently the only supported type. The secret must contain a JSON
    structure with the following keys: username—The Active Directory user name, along with the Domain Name System (DNS)
    domain name. For example, user@corp.example.com. The Active Directory user account must have read and mounting
    access to the Amazon FSx file system for Windows. password—The password of the Active Directory user account with
    read and mounting access to the Amaz"""

    inclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="InclusionPatterns")
    """A list of regular expression patterns to include certain files in your Amazon FSx file system. Files that match
    the patterns are included in the index. Files that don't match the patterns are excluded from the index. If a file
    matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the file isn't included
    in the index."""

    exclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExclusionPatterns")
    """A list of regular expression patterns to exclude certain files in your Amazon FSx file system. Files that match
    the patterns are excluded from the index. Files that don't match the patterns are included in the index. If a file
    matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the file isn't included
    in the index."""

    field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(default=UNSET, alias="FieldMappings")
    """A list of DataSourceToIndexFieldMapping objects that map Amazon FSx data source attributes or field names to
    Amazon Kendra index field names. To create custom fields, use the UpdateIndex API before you map to Amazon FSx
    fields. For more information, see Mapping data source fields. The Amazon FSx data source field names must exist in
    your Amazon FSx custom metadata."""


class FsxConfigurationDict(TypedDict):
    file_system_id: str
    file_system_type: Literal["WINDOWS"]
    vpc_configuration: DataSourceVpcConfigurationDict
    secret_arn: NotRequired[str]
    inclusion_patterns: NotRequired[list[str]]
    exclusion_patterns: NotRequired[list[str]]
    field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
