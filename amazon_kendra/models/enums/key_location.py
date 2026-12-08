from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyLocation(str, Enum):
    """The location of the key."""

    URL = "URL"
    SECRET_MANAGER = "SECRET_MANAGER"

    __str__ = str.__str__


KeyLocationOrStr: TypeAlias = Annotated[KeyLocation | str, open_enum_validator(KeyLocation)]
