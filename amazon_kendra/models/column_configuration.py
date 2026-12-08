from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict


class ColumnConfiguration(SdkBaseModel):
    document_id_column_name: str = Field(alias="DocumentIdColumnName")
    """The column that provides the document's identifier."""

    document_data_column_name: str = Field(alias="DocumentDataColumnName")
    """The column that contains the contents of the document."""

    document_title_column_name: Optional[str] = Field(default=UNSET, alias="DocumentTitleColumnName")
    """The column that contains the title of the document."""

    field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(default=UNSET, alias="FieldMappings")
    """An array of objects that map database column names to the corresponding fields in an index. You must first create
    the fields in the index using the UpdateIndex API."""

    change_detecting_columns: list[str] = Field(alias="ChangeDetectingColumns")
    """One to five columns that indicate when a document in the database has changed."""


class ColumnConfigurationDict(TypedDict):
    document_id_column_name: str
    document_data_column_name: str
    document_title_column_name: NotRequired[str]
    field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    change_detecting_columns: list[str]
