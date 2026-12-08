from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthenticationTypeSharePointConfiguration(str, Enum):
    """Whether you want to connect to SharePoint Online using basic authentication of user name and password, or OAuth
    authentication of user name, password, client ID, and client secret, or AD App-only authentication of client
    secret."""

    HTTP_BASIC = "HTTP_BASIC"
    OAUTH2 = "OAUTH2"

    __str__ = str.__str__


AuthenticationTypeSharePointConfigurationOrStr: TypeAlias = Annotated[
    AuthenticationTypeSharePointConfiguration | str, open_enum_validator(AuthenticationTypeSharePointConfiguration)
]
