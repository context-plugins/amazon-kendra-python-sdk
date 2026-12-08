from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Access(str, Enum):
    """Whether to allow or deny document access to the principal."""

    ALLOW = "ALLOW"
    DENY = "DENY"

    __str__ = str.__str__


AccessOrStr: TypeAlias = Annotated[Access | str, open_enum_validator(Access)]
