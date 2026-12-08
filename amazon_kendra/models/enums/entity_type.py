from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntityType(str, Enum):
    """Specifies whether you are configuring a User or a Group."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


EntityTypeOrStr: TypeAlias = Annotated[EntityType | str, open_enum_validator(EntityType)]
