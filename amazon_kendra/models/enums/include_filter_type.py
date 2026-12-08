from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludeFilterType(str, Enum):
    ACTIVE_USER = "ACTIVE_USER"
    STANDARD_USER = "STANDARD_USER"

    __str__ = str.__str__


IncludeFilterTypeOrStr: TypeAlias = Annotated[IncludeFilterType | str, open_enum_validator(IncludeFilterType)]
