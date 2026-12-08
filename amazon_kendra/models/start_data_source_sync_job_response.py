from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartDataSourceSyncJobResponse(SdkBaseModel):
    execution_id: Optional[str] = Field(default=UNSET, alias="ExecutionId")
    """Identifies a particular synchronization job."""


class StartDataSourceSyncJobResponseDict(TypedDict):
    execution_id: NotRequired[str]
