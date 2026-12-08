from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortOrder(str, Enum):
    """The order that the results should be returned in. In case of ties, the relevance assigned to the result by Amazon
    Kendra is used as the tie-breaker."""

    DESC = "DESC"
    ASC = "ASC"

    __str__ = str.__str__


SortOrderOrStr: TypeAlias = Annotated[SortOrder | str, open_enum_validator(SortOrder)]
