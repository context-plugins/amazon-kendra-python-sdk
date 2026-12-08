from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataSourceSyncJobMetricTarget(SdkBaseModel):
    data_source_id: str = Field(alias="DataSourceId")
    """The ID of the data source that is running the sync job."""

    data_source_sync_job_id: Optional[str] = Field(default=UNSET, alias="DataSourceSyncJobId")
    """The ID of the sync job that is running on the data source. If the ID of a sync job is not provided and there is a
    sync job running, then the ID of this sync job is used and metrics are generated for this sync job. If the ID of a
    sync job is not provided and there is no sync job running, then no metrics are generated and documents are
    indexed/deleted at the index level without sync job metrics included."""


class DataSourceSyncJobMetricTargetDict(TypedDict):
    data_source_id: str
    data_source_sync_job_id: NotRequired[str]
