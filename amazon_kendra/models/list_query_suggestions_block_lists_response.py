from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_suggestions_block_list_summary import QuerySuggestionsBlockListSummary, QuerySuggestionsBlockListSummaryDict


class ListQuerySuggestionsBlockListsResponse(SdkBaseModel):
    block_list_summary_items: Optional[list[QuerySuggestionsBlockListSummary]] = Field(
        default=UNSET, alias="BlockListSummaryItems"
    )
    """Summary items for a block list. This includes summary items on the block list ID, block list name, when the block
    list was created, when the block list was last updated, and the count of block words/phrases in the block list. For
    information on the current quota limits for block lists, see Quotas for Amazon Kendra."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to
    retrieve the next set of block lists."""


class ListQuerySuggestionsBlockListsResponseDict(TypedDict):
    block_list_summary_items: NotRequired[list[QuerySuggestionsBlockListSummaryDict]]
    next_token: NotRequired[str]
