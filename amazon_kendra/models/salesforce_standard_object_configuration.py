from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict
from .enums.name import NameOrStr


class SalesforceStandardObjectConfiguration(SdkBaseModel):
    name: NameOrStr = Field(alias="Name")
    """The name of the standard object."""

    document_data_field_name: str = Field(alias="DocumentDataFieldName")
    """The name of the field in the standard object table that contains the document contents."""

    document_title_field_name: Optional[str] = Field(default=UNSET, alias="DocumentTitleFieldName")
    """The name of the field in the standard object table that contains the document title."""

    field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(default=UNSET, alias="FieldMappings")
    """Maps attributes or field names of the standard object to Amazon Kendra index field names. To create custom
    fields, use the UpdateIndex API before you map to Salesforce fields. For more information, see Mapping data source
    fields. The Salesforce data source field names must exist in your Salesforce custom metadata."""


class SalesforceStandardObjectConfigurationDict(TypedDict):
    name: NameOrStr
    document_data_field_name: str
    document_title_field_name: NotRequired[str]
    field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
