from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDataSourceSyncJob(str, Enum):
    """The execution status of the synchronization job. When the Status field is set to SUCCEEDED, the synchronization
    job is done. If the status code is set to FAILED, the ErrorCode and ErrorMessage fields give you the reason for the
    failure."""

    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"
    SYNCING = "SYNCING"
    INCOMPLETE = "INCOMPLETE"
    STOPPING = "STOPPING"
    ABORTED = "ABORTED"
    SYNCING_INDEXING = "SYNCING_INDEXING"

    __str__ = str.__str__


StatusDataSourceSyncJobOrStr: TypeAlias = Annotated[
    StatusDataSourceSyncJob | str, open_enum_validator(StatusDataSourceSyncJob)
]
