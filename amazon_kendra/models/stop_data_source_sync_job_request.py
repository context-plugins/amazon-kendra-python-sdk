from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopDataSourceSyncJobRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the data source connector for which to stop the synchronization jobs."""

    index_id: str = Field(alias="IndexId")
    """The identifier of the index used with the data source connector."""


class StopDataSourceSyncJobRequestDict(TypedDict):
    id: str
    index_id: str
