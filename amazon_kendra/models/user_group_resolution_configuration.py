from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.user_group_resolution_mode import UserGroupResolutionModeOrStr


class UserGroupResolutionConfiguration(SdkBaseModel):
    user_group_resolution_mode: UserGroupResolutionModeOrStr = Field(alias="UserGroupResolutionMode")
    """The identity store provider (mode) you want to use to get users and groups. IAM Identity Center is currently the
    only available mode. Your users and groups must exist in an IAM Identity Center identity source in order to use this
    mode."""


class UserGroupResolutionConfigurationDict(TypedDict):
    user_group_resolution_mode: UserGroupResolutionModeOrStr
