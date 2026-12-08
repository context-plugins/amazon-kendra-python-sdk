from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntityTypeExperienceEntitiesSummary(str, Enum):
    """Shows the type as User or Group."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


EntityTypeExperienceEntitiesSummaryOrStr: TypeAlias = Annotated[
    EntityTypeExperienceEntitiesSummary | str, open_enum_validator(EntityTypeExperienceEntitiesSummary)
]
