from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SlackEntityList(str, Enum):
    PUBLIC_CHANNEL = "PUBLIC_CHANNEL"
    PRIVATE_CHANNEL = "PRIVATE_CHANNEL"
    GROUP_MESSAGE = "GROUP_MESSAGE"
    DIRECT_MESSAGE = "DIRECT_MESSAGE"

    __str__ = str.__str__


SlackEntityListOrStr: TypeAlias = Annotated[SlackEntityList | str, open_enum_validator(SlackEntityList)]
