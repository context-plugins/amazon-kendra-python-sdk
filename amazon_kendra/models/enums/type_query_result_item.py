from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeQueryResultItem(str, Enum):
    """The type of document within the response. For example, a response could include a question-answer that's relevant
    to the query."""

    DOCUMENT = "DOCUMENT"
    QUESTION_ANSWER = "QUESTION_ANSWER"
    ANSWER = "ANSWER"

    __str__ = str.__str__


TypeQueryResultItemOrStr: TypeAlias = Annotated[TypeQueryResultItem | str, open_enum_validator(TypeQueryResultItem)]
