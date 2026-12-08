from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_summary import DataSourceSummary, DataSourceSummaryDict


class ListDataSourcesResponse(SdkBaseModel):
    summary_items: Optional[list[DataSourceSummary]] = Field(default=UNSET, alias="SummaryItems")
    """An array of summary information for one or more data source connector."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to
    retrieve the next set of data source connectors."""


class ListDataSourcesResponseDict(TypedDict):
    summary_items: NotRequired[list[DataSourceSummaryDict]]
    next_token: NotRequired[str]
