from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopDataSourceSyncJob(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_STOP_DATA_SOURCE_SYNC_JOB = "AWSKendraFrontendService.StopDataSourceSyncJob"

    __str__ = str.__str__


XAmzTargetStopDataSourceSyncJobOrStr: TypeAlias = Annotated[
    XAmzTargetStopDataSourceSyncJob | str, open_enum_validator(XAmzTargetStopDataSourceSyncJob)
]
