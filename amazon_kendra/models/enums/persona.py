from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Persona(str, Enum):
    """The persona that defines the specific permissions of the user or group in your IAM Identity Center identity
    source. The available personas or access roles are Owner and Viewer. For more information on these personas, see
    Providing access to your search page."""

    OWNER = "OWNER"
    VIEWER = "VIEWER"

    __str__ = str.__str__


PersonaOrStr: TypeAlias = Annotated[Persona | str, open_enum_validator(Persona)]
