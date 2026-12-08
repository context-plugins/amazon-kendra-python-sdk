from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict


class WorkDocsConfiguration(SdkBaseModel):
    organization_id: str = Field(alias="OrganizationId")
    """The identifier of the directory corresponding to your WorkDocs site repository. You can find the organization ID
    in the Directory Service by going to Active Directory, then Directories. Your WorkDocs site directory has an ID,
    which is the organization ID. You can also set up a new WorkDocs directory in the Directory Service console and
    enable a WorkDocs site for the directory in the WorkDocs console."""

    crawl_comments: Optional[bool] = Field(default=UNSET, alias="CrawlComments")
    """TRUE to include comments on documents in your index. Including comments in your index means each comment is a
    document that can be searched on. The default is set to FALSE."""

    use_change_log: Optional[bool] = Field(default=UNSET, alias="UseChangeLog")
    """TRUE to use the WorkDocs change log to determine which documents require updating in the index. Depending on the
    change log's size, it may take longer for Amazon Kendra to use the change log than to scan all of your documents in
    WorkDocs."""

    inclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="InclusionPatterns")
    """A list of regular expression patterns to include certain files in your WorkDocs site repository. Files that match
    the patterns are included in the index. Files that don't match the patterns are excluded from the index. If a file
    matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the file isn't included
    in the index."""

    exclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExclusionPatterns")
    """A list of regular expression patterns to exclude certain files in your WorkDocs site repository. Files that match
    the patterns are excluded from the index. Files that don’t match the patterns are included in the index. If a file
    matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the file isn't included
    in the index."""

    field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(default=UNSET, alias="FieldMappings")
    """A list of DataSourceToIndexFieldMapping objects that map WorkDocs data source attributes or field names to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to WorkDocs fields. For
    more information, see Mapping data source fields. The WorkDocs data source field names must exist in your WorkDocs
    custom metadata."""


class WorkDocsConfigurationDict(TypedDict):
    organization_id: str
    crawl_comments: NotRequired[bool]
    use_change_log: NotRequired[bool]
    inclusion_patterns: NotRequired[list[str]]
    exclusion_patterns: NotRequired[list[str]]
    field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
