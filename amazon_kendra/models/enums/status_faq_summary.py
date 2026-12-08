from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusFaqSummary(str, Enum):
    """The current status of the FAQ. When the status is ACTIVE the FAQ is ready for use."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusFaqSummaryOrStr: TypeAlias = Annotated[StatusFaqSummary | str, open_enum_validator(StatusFaqSummary)]
