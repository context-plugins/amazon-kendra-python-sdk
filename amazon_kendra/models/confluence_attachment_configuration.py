from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .confluence_attachment_to_index_field_mapping import (
    ConfluenceAttachmentToIndexFieldMapping,
    ConfluenceAttachmentToIndexFieldMappingDict,
)


class ConfluenceAttachmentConfiguration(SdkBaseModel):
    crawl_attachments: Optional[bool] = Field(default=UNSET, alias="CrawlAttachments")
    """TRUE to index attachments of pages and blogs in Confluence."""

    attachment_field_mappings: Optional[list[ConfluenceAttachmentToIndexFieldMapping]] = Field(
        default=UNSET, alias="AttachmentFieldMappings"
    )
    """Maps attributes or field names of Confluence attachments to Amazon Kendra index field names. To create custom
    fields, use the UpdateIndex API before you map to Confluence fields. For more information, see Mapping data source
    fields. The Confluence data source field names must exist in your Confluence custom metadata. If you specify the
    AttachentFieldMappings parameter, you must specify at least one field mapping."""


class ConfluenceAttachmentConfigurationDict(TypedDict):
    crawl_attachments: NotRequired[bool]
    attachment_field_mappings: NotRequired[list[ConfluenceAttachmentToIndexFieldMappingDict]]
