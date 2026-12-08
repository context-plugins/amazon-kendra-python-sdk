from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusExperiencesSummary(str, Enum):
    """The processing status of your Amazon Kendra experience."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusExperiencesSummaryOrStr: TypeAlias = Annotated[
    StatusExperiencesSummary | str, open_enum_validator(StatusExperiencesSummary)
]
