from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDataSourceSyncJobs(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_LIST_DATA_SOURCE_SYNC_JOBS = "AWSKendraFrontendService.ListDataSourceSyncJobs"

    __str__ = str.__str__


XAmzTargetListDataSourceSyncJobsOrStr: TypeAlias = Annotated[
    XAmzTargetListDataSourceSyncJobs | str, open_enum_validator(XAmzTargetListDataSourceSyncJobs)
]
