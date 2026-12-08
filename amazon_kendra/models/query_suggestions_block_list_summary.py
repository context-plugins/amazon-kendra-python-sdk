from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_query_suggestions_block_list_summary import StatusQuerySuggestionsBlockListSummaryOrStr


class QuerySuggestionsBlockListSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of a block list."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the block list."""

    status: Optional[StatusQuerySuggestionsBlockListSummaryOrStr] = Field(default=UNSET, alias="Status")
    """The status of the block list."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The Unix timestamp when the block list was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The Unix timestamp when the block list was last updated."""

    item_count: Optional[int] = Field(default=UNSET, alias="ItemCount")
    """The number of items in the block list file."""


class QuerySuggestionsBlockListSummaryDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusQuerySuggestionsBlockListSummaryOrStr]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    item_count: NotRequired[int]
