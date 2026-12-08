from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusThesaurusSummary(str, Enum):
    """The status of the thesaurus."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    UPDATING = "UPDATING"
    ACTIVE_BUT_UPDATE_FAILED = "ACTIVE_BUT_UPDATE_FAILED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusThesaurusSummaryOrStr: TypeAlias = Annotated[
    StatusThesaurusSummary | str, open_enum_validator(StatusThesaurusSummary)
]
