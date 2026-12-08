from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_filter import StatusFilterOrStr
from .time_range import TimeRange, TimeRangeDict


class ListDataSourceSyncJobsRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the data source connector."""

    index_id: str = Field(alias="IndexId")
    """The identifier of the index used with the data source connector."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a
    pagination token in the response. You can use this pagination token to retrieve the next set of jobs."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of synchronization jobs to return in the response. If there are fewer results in the list,
    this response contains only the actual results."""

    start_time_filter: Optional[TimeRange] = Field(default=UNSET, alias="StartTimeFilter")
    status_filter: Optional[StatusFilterOrStr] = Field(default=UNSET, alias="StatusFilter")
    """Only returns synchronization jobs with the Status field equal to the specified status."""


class ListDataSourceSyncJobsRequestDict(TypedDict):
    id: str
    index_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    start_time_filter: NotRequired[TimeRangeDict]
    status_filter: NotRequired[StatusFilterOrStr]
