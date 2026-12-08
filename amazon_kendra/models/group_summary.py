from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupSummary(SdkBaseModel):
    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The identifier of the group you want group summary information on."""

    ordering_id: Optional[int] = Field(default=UNSET, alias="OrderingId")
    """The timestamp identifier used for the latest PUT or DELETE action."""


class GroupSummaryDict(TypedDict):
    group_id: NotRequired[str]
    ordering_id: NotRequired[int]
