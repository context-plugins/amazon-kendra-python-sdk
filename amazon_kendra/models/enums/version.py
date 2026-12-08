from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Version(str, Enum):
    """The version or the type of Confluence installation to connect to."""

    CLOUD = "CLOUD"
    SERVER = "SERVER"

    __str__ = str.__str__


VersionOrStr: TypeAlias = Annotated[Version | str, open_enum_validator(Version)]
