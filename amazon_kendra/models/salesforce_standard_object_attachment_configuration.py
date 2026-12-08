from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict


class SalesforceStandardObjectAttachmentConfiguration(SdkBaseModel):
    document_title_field_name: Optional[str] = Field(default=UNSET, alias="DocumentTitleFieldName")
    """The name of the field used for the document title."""

    field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(default=UNSET, alias="FieldMappings")
    """One or more objects that map fields in attachments to Amazon Kendra index fields."""


class SalesforceStandardObjectAttachmentConfigurationDict(TypedDict):
    document_title_field_name: NotRequired[str]
    field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
