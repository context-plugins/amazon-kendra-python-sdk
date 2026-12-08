from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .confluence_page_to_index_field_mapping import (
    ConfluencePageToIndexFieldMapping,
    ConfluencePageToIndexFieldMappingDict,
)


class ConfluencePageConfiguration(SdkBaseModel):
    page_field_mappings: Optional[list[ConfluencePageToIndexFieldMapping]] = Field(
        default=UNSET, alias="PageFieldMappings"
    )
    """Maps attributes or field names of Confluence pages to Amazon Kendra index field names. To create custom fields,
    use the UpdateIndex API before you map to Confluence fields. For more information, see Mapping data source fields.
    The Confluence data source field names must exist in your Confluence custom metadata. If you specify the
    PageFieldMappings parameter, you must specify at least one field mapping."""


class ConfluencePageConfigurationDict(TypedDict):
    page_field_mappings: NotRequired[list[ConfluencePageToIndexFieldMappingDict]]
