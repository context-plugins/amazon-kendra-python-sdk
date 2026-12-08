from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFeaturedResultsItem(str, Enum):
    """The type of document within the featured result response. For example, a response could include a question-answer
    type that's relevant to the query."""

    DOCUMENT = "DOCUMENT"
    QUESTION_ANSWER = "QUESTION_ANSWER"
    ANSWER = "ANSWER"

    __str__ = str.__str__


TypeFeaturedResultsItemOrStr: TypeAlias = Annotated[
    TypeFeaturedResultsItem | str, open_enum_validator(TypeFeaturedResultsItem)
]
