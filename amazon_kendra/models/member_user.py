from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MemberUser(SdkBaseModel):
    user_id: str = Field(alias="UserId")
    """The identifier of the user you want to map to a group."""


class MemberUserDict(TypedDict):
    user_id: str
