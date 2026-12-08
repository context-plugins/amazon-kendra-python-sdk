from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsKendraFrontendServiceFaqsApi(str, Enum):
    """The status of the FAQ. It is ready to use when the status is ACTIVE."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAwsKendraFrontendServiceFaqsApiOrStr: TypeAlias = Annotated[
    StatusAwsKendraFrontendServiceFaqsApi | str, open_enum_validator(StatusAwsKendraFrontendServiceFaqsApi)
]
