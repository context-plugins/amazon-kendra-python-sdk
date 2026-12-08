from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndpointType(str, Enum):
    """The type of endpoint for your Amazon Kendra experience. The type currently available is HOME, which is a unique
    and fully hosted URL to the home page of your Amazon Kendra experience."""

    HOME = "HOME"

    __str__ = str.__str__


EndpointTypeOrStr: TypeAlias = Annotated[EndpointType | str, open_enum_validator(EndpointType)]
