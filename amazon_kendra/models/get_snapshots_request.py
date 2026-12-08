from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interval import IntervalOrStr
from .enums.metric_type import MetricTypeOrStr


class GetSnapshotsRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index to get search metrics data."""

    interval: IntervalOrStr = Field(alias="Interval")
    """The time interval or time window to get search metrics data. The time interval uses the time zone of your index.
    You can view data in the following time windows: THIS_WEEK: The current week, starting on the Sunday and ending on
    the day before the current date. ONE_WEEK_AGO: The previous week, starting on the Sunday and ending on the following
    Saturday. TWO_WEEKS_AGO: The week before the previous week, starting on the Sunday and ending on the following
    Saturday. THIS_MONTH: The current month, starting on the first day of the month and ending on the day before the
    current date. ONE_MONTH_AGO: Th"""

    metric_type: MetricTypeOrStr = Field(alias="MetricType")
    """The metric you want to retrieve. You can specify only one metric per call. For more information about the metrics
    you can view, see Gaining insights with search analytics."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a
    pagination token in the response. You can use this pagination token to retrieve the next set of search metrics
    data."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of returned data for the metric."""


class GetSnapshotsRequestDict(TypedDict):
    index_id: str
    interval: IntervalOrStr
    metric_type: MetricTypeOrStr
    next_token: NotRequired[str]
    max_results: NotRequired[int]
