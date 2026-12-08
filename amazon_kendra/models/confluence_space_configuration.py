from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .confluence_space_to_index_field_mapping import (
    ConfluenceSpaceToIndexFieldMapping,
    ConfluenceSpaceToIndexFieldMappingDict,
)


class ConfluenceSpaceConfiguration(SdkBaseModel):
    crawl_personal_spaces: Optional[bool] = Field(default=UNSET, alias="CrawlPersonalSpaces")
    """TRUE to index personal spaces. You can add restrictions to items in personal spaces. If personal spaces are
    indexed, queries without user context information may return restricted items from a personal space in their
    results. For more information, see Filtering on user context."""

    crawl_archived_spaces: Optional[bool] = Field(default=UNSET, alias="CrawlArchivedSpaces")
    """TRUE to index archived spaces."""

    include_spaces: Optional[list[str]] = Field(default=UNSET, alias="IncludeSpaces")
    """A list of space keys for Confluence spaces. If you include a key, the blogs, documents, and attachments in the
    space are indexed. Spaces that aren't in the list aren't indexed. A space in the list must exist. Otherwise, Amazon
    Kendra logs an error when the data source is synchronized. If a space is in both the IncludeSpaces and the
    ExcludeSpaces list, the space is excluded."""

    exclude_spaces: Optional[list[str]] = Field(default=UNSET, alias="ExcludeSpaces")
    """A list of space keys of Confluence spaces. If you include a key, the blogs, documents, and attachments in the
    space are not indexed. If a space is in both the ExcludeSpaces and the IncludeSpaces list, the space is excluded."""

    space_field_mappings: Optional[list[ConfluenceSpaceToIndexFieldMapping]] = Field(
        default=UNSET, alias="SpaceFieldMappings"
    )
    """Maps attributes or field names of Confluence spaces to Amazon Kendra index field names. To create custom fields,
    use the UpdateIndex API before you map to Confluence fields. For more information, see Mapping data source fields.
    The Confluence data source field names must exist in your Confluence custom metadata. If you specify the
    SpaceFieldMappings parameter, you must specify at least one field mapping."""


class ConfluenceSpaceConfigurationDict(TypedDict):
    crawl_personal_spaces: NotRequired[bool]
    crawl_archived_spaces: NotRequired[bool]
    include_spaces: NotRequired[list[str]]
    exclude_spaces: NotRequired[list[str]]
    space_field_mappings: NotRequired[list[ConfluenceSpaceToIndexFieldMappingDict]]
