from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsKendraFrontendServiceRescoreExecutionPlanApi(str, Enum):
    """The current status of the rescore execution plan. When the value is ACTIVE, the rescore execution plan is ready
    for use. If the Status field value is FAILED, the ErrorMessage field contains a message that explains why."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAwsKendraFrontendServiceRescoreExecutionPlanApiOrStr: TypeAlias = Annotated[
    StatusAwsKendraFrontendServiceRescoreExecutionPlanApi | str,
    open_enum_validator(StatusAwsKendraFrontendServiceRescoreExecutionPlanApi),
]
