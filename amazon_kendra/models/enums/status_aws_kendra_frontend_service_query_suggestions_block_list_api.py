from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsKendraFrontendServiceQuerySuggestionsBlockListApi(str, Enum):
    """The current status of the block list. When the value is ACTIVE, the block list is ready for use."""

    ACTIVE = "ACTIVE"
    CREATING = "CREATING"
    DELETING = "DELETING"
    UPDATING = "UPDATING"
    ACTIVE_BUT_UPDATE_FAILED = "ACTIVE_BUT_UPDATE_FAILED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAwsKendraFrontendServiceQuerySuggestionsBlockListApiOrStr: TypeAlias = Annotated[
    StatusAwsKendraFrontendServiceQuerySuggestionsBlockListApi | str,
    open_enum_validator(StatusAwsKendraFrontendServiceQuerySuggestionsBlockListApi),
]
