from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RelevanceValue(str, Enum):
    """Whether the document was relevant or not relevant to the search."""

    RELEVANT = "RELEVANT"
    NOT_RELEVANT = "NOT_RELEVANT"

    __str__ = str.__str__


RelevanceValueOrStr: TypeAlias = Annotated[RelevanceValue | str, open_enum_validator(RelevanceValue)]
