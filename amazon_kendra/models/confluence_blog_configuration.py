from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .confluence_blog_to_index_field_mapping import (
    ConfluenceBlogToIndexFieldMapping,
    ConfluenceBlogToIndexFieldMappingDict,
)


class ConfluenceBlogConfiguration(SdkBaseModel):
    blog_field_mappings: Optional[list[ConfluenceBlogToIndexFieldMapping]] = Field(
        default=UNSET, alias="BlogFieldMappings"
    )
    """Maps attributes or field names of Confluence blogs to Amazon Kendra index field names. To create custom fields,
    use the UpdateIndex API before you map to Confluence fields. For more information, see Mapping data source fields.
    The Confluence data source field names must exist in your Confluence custom metadata. If you specify the
    BlogFieldMappings parameter, you must specify at least one field mapping."""


class ConfluenceBlogConfigurationDict(TypedDict):
    blog_field_mappings: NotRequired[list[ConfluenceBlogToIndexFieldMappingDict]]
