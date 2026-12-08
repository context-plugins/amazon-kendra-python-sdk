from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryResultTypeFilter(str, Enum):
    """Sets the type of query result or response. Only results for the specified type are returned."""

    DOCUMENT = "DOCUMENT"
    QUESTION_ANSWER = "QUESTION_ANSWER"
    ANSWER = "ANSWER"

    __str__ = str.__str__


QueryResultTypeFilterOrStr: TypeAlias = Annotated[
    QueryResultTypeFilter | str, open_enum_validator(QueryResultTypeFilter)
]
