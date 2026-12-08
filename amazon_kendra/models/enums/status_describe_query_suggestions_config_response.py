from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDescribeQuerySuggestionsConfigResponse(str, Enum):
    """Whether the status of query suggestions settings is currently ACTIVE or UPDATING. Active means the current
    settings apply and Updating means your changed settings are in the process of applying."""

    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"

    __str__ = str.__str__


StatusDescribeQuerySuggestionsConfigResponseOrStr: TypeAlias = Annotated[
    StatusDescribeQuerySuggestionsConfigResponse | str,
    open_enum_validator(StatusDescribeQuerySuggestionsConfigResponse),
]
