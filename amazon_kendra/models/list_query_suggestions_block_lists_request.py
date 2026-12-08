from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListQuerySuggestionsBlockListsRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index for a list of all block lists that exist for that index. For information on the
    current quota limits for block lists, see Quotas for Amazon Kendra."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a
    pagination token in the response. You can use this pagination token to retrieve the next set of block lists
    (BlockListSummaryItems)."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of block lists to return."""


class ListQuerySuggestionsBlockListsRequestDict(TypedDict):
    index_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
