from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRescoreExecutionPlanSummary(str, Enum):
    """The current status of the rescore execution plan. When the value is ACTIVE, the rescore execution plan is ready
    for use."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusRescoreExecutionPlanSummaryOrStr: TypeAlias = Annotated[
    StatusRescoreExecutionPlanSummary | str, open_enum_validator(StatusRescoreExecutionPlanSummary)
]
