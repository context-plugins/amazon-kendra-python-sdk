from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsKendraFrontendServiceIndexesApi(str, Enum):
    """The current status of the index. When the value is ACTIVE, the index is ready for use. If the Status field value
    is FAILED, the ErrorMessage field contains a message that explains why."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    FAILED = "FAILED"
    UPDATING = "UPDATING"
    SYSTEM_UPDATING = "SYSTEM_UPDATING"

    __str__ = str.__str__


StatusAwsKendraFrontendServiceIndexesApiOrStr: TypeAlias = Annotated[
    StatusAwsKendraFrontendServiceIndexesApi | str, open_enum_validator(StatusAwsKendraFrontendServiceIndexesApi)
]
