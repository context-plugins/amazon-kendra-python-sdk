from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_control_list_configuration import AccessControlListConfiguration, AccessControlListConfigurationDict
from .documents_metadata_configuration import DocumentsMetadataConfiguration, DocumentsMetadataConfigurationDict


class S3DataSourceConfiguration(SdkBaseModel):
    bucket_name: str = Field(alias="BucketName")
    """The name of the bucket that contains the documents."""

    inclusion_prefixes: Optional[list[str]] = Field(default=UNSET, alias="InclusionPrefixes")
    """A list of S3 prefixes for the documents that should be included in the index."""

    inclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="InclusionPatterns")
    """A list of glob patterns (patterns that can expand a wildcard pattern into a list of path names that match the
    given pattern) for certain file names and file types to include in your index. If a document matches both an
    inclusion and exclusion prefix or pattern, the exclusion prefix takes precendence and the document is not indexed.
    Examples of glob patterns include: /myapp/config/*—All files inside config directory. **/*.png—All .png files in all
    directories. **/*.{png, ico, md}—All .png, .ico or .md files in all directories. /myapp/src/**/*.ts—All .ts files
    inside src directory (and all its s"""

    exclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExclusionPatterns")
    """A list of glob patterns (patterns that can expand a wildcard pattern into a list of path names that match the
    given pattern) for certain file names and file types to exclude from your index. If a document matches both an
    inclusion and exclusion prefix or pattern, the exclusion prefix takes precendence and the document is not indexed.
    Examples of glob patterns include: /myapp/config/*—All files inside config directory. **/*.png—All .png files in all
    directories. **/*.{png, ico, md}—All .png, .ico or .md files in all directories. /myapp/src/**/*.ts—All .ts files
    inside src directory (and all its"""

    documents_metadata_configuration: Optional[DocumentsMetadataConfiguration] = Field(
        default=UNSET, alias="DocumentsMetadataConfiguration"
    )
    access_control_list_configuration: Optional[AccessControlListConfiguration] = Field(
        default=UNSET, alias="AccessControlListConfiguration"
    )


class S3DataSourceConfigurationDict(TypedDict):
    bucket_name: str
    inclusion_prefixes: NotRequired[list[str]]
    inclusion_patterns: NotRequired[list[str]]
    exclusion_patterns: NotRequired[list[str]]
    documents_metadata_configuration: NotRequired[DocumentsMetadataConfigurationDict]
    access_control_list_configuration: NotRequired[AccessControlListConfigurationDict]
