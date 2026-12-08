from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartDataSourceSyncJob(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_START_DATA_SOURCE_SYNC_JOB = "AWSKendraFrontendService.StartDataSourceSyncJob"

    __str__ = str.__str__


XAmzTargetStartDataSourceSyncJobOrStr: TypeAlias = Annotated[
    XAmzTargetStartDataSourceSyncJob | str, open_enum_validator(XAmzTargetStartDataSourceSyncJob)
]
