from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict


class ServiceNowServiceCatalogConfiguration(SdkBaseModel):
    crawl_attachments: Optional[bool] = Field(default=UNSET, alias="CrawlAttachments")
    """TRUE to index attachments to service catalog items."""

    include_attachment_file_patterns: Optional[list[str]] = Field(default=UNSET, alias="IncludeAttachmentFilePatterns")
    """A list of regular expression patterns to include certain attachments of catalogs in your ServiceNow. Item that
    match the patterns are included in the index. Items that don't match the patterns are excluded from the index. If an
    item matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the item isn't
    included in the index. The regex is applied to the file name of the attachment."""

    exclude_attachment_file_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExcludeAttachmentFilePatterns")
    """A list of regular expression patterns to exclude certain attachments of catalogs in your ServiceNow. Item that
    match the patterns are excluded from the index. Items that don't match the patterns are included in the index. If an
    item matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the item isn't
    included in the index. The regex is applied to the file name of the attachment."""

    document_data_field_name: str = Field(alias="DocumentDataFieldName")
    """The name of the ServiceNow field that is mapped to the index document contents field in the Amazon Kendra
    index."""

    document_title_field_name: Optional[str] = Field(default=UNSET, alias="DocumentTitleFieldName")
    """The name of the ServiceNow field that is mapped to the index document title field."""

    field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(default=UNSET, alias="FieldMappings")
    """Maps attributes or field names of catalogs to Amazon Kendra index field names. To create custom fields, use the
    UpdateIndex API before you map to ServiceNow fields. For more information, see Mapping data source fields. The
    ServiceNow data source field names must exist in your ServiceNow custom metadata."""


class ServiceNowServiceCatalogConfigurationDict(TypedDict):
    crawl_attachments: NotRequired[bool]
    include_attachment_file_patterns: NotRequired[list[str]]
    exclude_attachment_file_patterns: NotRequired[list[str]]
    document_data_field_name: str
    document_title_field_name: NotRequired[str]
    field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
