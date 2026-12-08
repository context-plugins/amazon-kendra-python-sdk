from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_sync_job import DataSourceSyncJob, DataSourceSyncJobDict


class ListDataSourceSyncJobsResponse(SdkBaseModel):
    history: Optional[list[DataSourceSyncJob]] = Field(default=UNSET, alias="History")
    """A history of synchronization jobs for the data source connector."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to
    retrieve the next set of jobs."""


class ListDataSourceSyncJobsResponseDict(TypedDict):
    history: NotRequired[list[DataSourceSyncJobDict]]
    next_token: NotRequired[str]
