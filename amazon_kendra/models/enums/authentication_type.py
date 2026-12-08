from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthenticationType(str, Enum):
    """Whether you want to connect to Confluence using basic authentication of user name and password, or a personal
    access token. You can use a personal access token for Confluence Server."""

    HTTP_BASIC = "HTTP_BASIC"
    PAT = "PAT"

    __str__ = str.__str__


AuthenticationTypeOrStr: TypeAlias = Annotated[AuthenticationType | str, open_enum_validator(AuthenticationType)]
