from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemberGroup(SdkBaseModel):
    group_id: str = Field(alias="GroupId")
    """The identifier of the sub group you want to map to a group."""

    data_source_id: Optional[str] = Field(default=UNSET, alias="DataSourceId")
    """The identifier of the data source for the sub group you want to map to a group."""


class MemberGroupDict(TypedDict):
    group_id: str
    data_source_id: NotRequired[str]
