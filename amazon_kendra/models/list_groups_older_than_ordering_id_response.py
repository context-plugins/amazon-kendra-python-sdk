from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_summary import GroupSummary, GroupSummaryDict


class ListGroupsOlderThanOrderingIdResponse(SdkBaseModel):
    groups_summaries: Optional[list[GroupSummary]] = Field(default=UNSET, alias="GroupsSummaries")
    """Summary information for list of groups that are mapped to users before a given ordering or timestamp
    identifier."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to
    retrieve the next set of groups that are mapped to users before a given ordering or timestamp identifier."""


class ListGroupsOlderThanOrderingIdResponseDict(TypedDict):
    groups_summaries: NotRequired[list[GroupSummaryDict]]
    next_token: NotRequired[str]
