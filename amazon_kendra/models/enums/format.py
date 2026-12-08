from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Format(str, Enum):
    """If the Type of document within the response is ANSWER, then it is either a TABLE answer or TEXT answer. If it's a
    table answer, a table excerpt is returned in TableExcerpt. If it's a text answer, a text excerpt is returned in
    DocumentExcerpt."""

    TABLE = "TABLE"
    TEXT = "TEXT"

    __str__ = str.__str__


FormatOrStr: TypeAlias = Annotated[Format | str, open_enum_validator(Format)]
