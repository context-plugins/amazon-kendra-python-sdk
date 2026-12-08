from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict
from .enums.include_filter_type import IncludeFilterTypeOrStr


class SalesforceChatterFeedConfiguration(SdkBaseModel):
    document_data_field_name: str = Field(alias="DocumentDataFieldName")
    """The name of the column in the Salesforce FeedItem table that contains the content to index. Typically this is the
    Body column."""

    document_title_field_name: Optional[str] = Field(default=UNSET, alias="DocumentTitleFieldName")
    """The name of the column in the Salesforce FeedItem table that contains the title of the document. This is
    typically the Title column."""

    field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(default=UNSET, alias="FieldMappings")
    """Maps fields from a Salesforce chatter feed into Amazon Kendra index fields."""

    include_filter_types: Optional[list[IncludeFilterTypeOrStr]] = Field(default=UNSET, alias="IncludeFilterTypes")
    """Filters the documents in the feed based on status of the user. When you specify ACTIVE_USERS only documents from
    users who have an active account are indexed. When you specify STANDARD_USER only documents for Salesforce standard
    users are documented. You can specify both."""


class SalesforceChatterFeedConfigurationDict(TypedDict):
    document_data_field_name: str
    document_title_field_name: NotRequired[str]
    field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    include_filter_types: NotRequired[list[IncludeFilterTypeOrStr]]
