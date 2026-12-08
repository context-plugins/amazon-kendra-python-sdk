from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_source_field_name import DataSourceFieldNameOrStr


class ConfluenceAttachmentToIndexFieldMapping(SdkBaseModel):
    data_source_field_name: Optional[DataSourceFieldNameOrStr] = Field(default=UNSET, alias="DataSourceFieldName")
    """The name of the field in the data source. You must first create the index field using the UpdateIndex API."""

    date_field_format: Optional[str] = Field(default=UNSET, alias="DateFieldFormat")
    """The format for date fields in the data source. If the field specified in DataSourceFieldName is a date field you
    must specify the date format. If the field is not a date field, an exception is thrown."""

    index_field_name: Optional[str] = Field(default=UNSET, alias="IndexFieldName")
    """The name of the index field to map to the Confluence data source field. The index field type must match the
    Confluence field type."""


class ConfluenceAttachmentToIndexFieldMappingDict(TypedDict):
    data_source_field_name: NotRequired[DataSourceFieldNameOrStr]
    date_field_format: NotRequired[str]
    index_field_name: NotRequired[str]
