from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusQuerySuggestionsBlockListSummary(str, Enum):
    """The status of the block list."""

    ACTIVE = "ACTIVE"
    CREATING = "CREATING"
    DELETING = "DELETING"
    UPDATING = "UPDATING"
    ACTIVE_BUT_UPDATE_FAILED = "ACTIVE_BUT_UPDATE_FAILED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusQuerySuggestionsBlockListSummaryOrStr: TypeAlias = Annotated[
    StatusQuerySuggestionsBlockListSummary | str, open_enum_validator(StatusQuerySuggestionsBlockListSummary)
]
