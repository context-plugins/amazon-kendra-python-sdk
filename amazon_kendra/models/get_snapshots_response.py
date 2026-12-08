from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .time_range import TimeRange, TimeRangeDict


class GetSnapshotsResponse(SdkBaseModel):
    snap_shot_time_filter: Optional[TimeRange] = Field(default=UNSET, alias="SnapShotTimeFilter")
    snapshots_data_header: Optional[list[str]] = Field(default=UNSET, alias="SnapshotsDataHeader")
    """The column headers for the search metrics data."""

    snapshots_data: Optional[list[list[str]]] = Field(default=UNSET, alias="SnapshotsData")
    """The search metrics data. The data returned depends on the metric type you requested."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, Amazon Kendra returns this token, which you can use in a later request to retrieve
    the next set of search metrics data."""


class GetSnapshotsResponseDict(TypedDict):
    snap_shot_time_filter: NotRequired[TimeRangeDict]
    snapshots_data_header: NotRequired[list[str]]
    snapshots_data: NotRequired[list[list[str]]]
    next_token: NotRequired[str]
