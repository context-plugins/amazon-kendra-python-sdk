from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserGroupResolutionMode(str, Enum):
    """The identity store provider (mode) you want to use to get users and groups. IAM Identity Center is currently the
    only available mode. Your users and groups must exist in an IAM Identity Center identity source in order to use this
    mode."""

    AWS_SSO = "AWS_SSO"
    NONE = "NONE"

    __str__ = str.__str__


UserGroupResolutionModeOrStr: TypeAlias = Annotated[
    UserGroupResolutionMode | str, open_enum_validator(UserGroupResolutionMode)
]
