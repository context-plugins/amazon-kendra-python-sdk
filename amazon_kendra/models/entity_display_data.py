from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EntityDisplayData(SdkBaseModel):
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the user."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the group."""

    identified_user_name: Optional[str] = Field(default=UNSET, alias="IdentifiedUserName")
    """The user name of the user."""

    first_name: Optional[str] = Field(default=UNSET, alias="FirstName")
    """The first name of the user."""

    last_name: Optional[str] = Field(default=UNSET, alias="LastName")
    """The last name of the user."""


class EntityDisplayDataDict(TypedDict):
    user_name: NotRequired[str]
    group_name: NotRequired[str]
    identified_user_name: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
