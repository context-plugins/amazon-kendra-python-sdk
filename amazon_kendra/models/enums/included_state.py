from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludedState(str, Enum):
    DRAFT = "DRAFT"
    PUBLISHED = "PUBLISHED"
    ARCHIVED = "ARCHIVED"

    __str__ = str.__str__


IncludedStateOrStr: TypeAlias = Annotated[IncludedState | str, open_enum_validator(IncludedState)]
