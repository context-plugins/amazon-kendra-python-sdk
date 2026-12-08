from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataSourceToIndexFieldMapping(SdkBaseModel):
    data_source_field_name: str = Field(alias="DataSourceFieldName")
    """The name of the field in the data source. You must first create the index field using the UpdateIndex API."""

    date_field_format: Optional[str] = Field(default=UNSET, alias="DateFieldFormat")
    """The format for date fields in the data source. If the field specified in DataSourceFieldName is a date field, you
    must specify the date format. If the field is not a date field, an exception is thrown."""

    index_field_name: str = Field(alias="IndexFieldName")
    """The name of the index field to map to the data source field. The index field type must match the data source
    field type."""


class DataSourceToIndexFieldMappingDict(TypedDict):
    data_source_field_name: str
    date_field_format: NotRequired[str]
    index_field_name: str
