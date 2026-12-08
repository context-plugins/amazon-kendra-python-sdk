from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .index_configuration_summary import IndexConfigurationSummary, IndexConfigurationSummaryDict


class ListIndicesResponse(SdkBaseModel):
    index_configuration_summary_items: Optional[list[IndexConfigurationSummary]] = Field(
        default=UNSET, alias="IndexConfigurationSummaryItems"
    )
    """An array of summary information on the configuration of one or more indexes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to
    retrieve the next set of indexes."""


class ListIndicesResponseDict(TypedDict):
    index_configuration_summary_items: NotRequired[list[IndexConfigurationSummaryDict]]
    next_token: NotRequired[str]
