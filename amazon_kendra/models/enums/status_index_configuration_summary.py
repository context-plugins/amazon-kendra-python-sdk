from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusIndexConfigurationSummary(str, Enum):
    """The current status of the index. When the status is ACTIVE, the index is ready to search."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    FAILED = "FAILED"
    UPDATING = "UPDATING"
    SYSTEM_UPDATING = "SYSTEM_UPDATING"

    __str__ = str.__str__


StatusIndexConfigurationSummaryOrStr: TypeAlias = Annotated[
    StatusIndexConfigurationSummary | str, open_enum_validator(StatusIndexConfigurationSummary)
]
