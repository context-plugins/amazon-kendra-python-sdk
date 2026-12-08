from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusFilter(str, Enum):
    """Only returns synchronization jobs with the Status field equal to the specified status."""

    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"
    SYNCING = "SYNCING"
    INCOMPLETE = "INCOMPLETE"
    STOPPING = "STOPPING"
    ABORTED = "ABORTED"
    SYNCING_INDEXING = "SYNCING_INDEXING"

    __str__ = str.__str__


StatusFilterOrStr: TypeAlias = Annotated[StatusFilter | str, open_enum_validator(StatusFilter)]
