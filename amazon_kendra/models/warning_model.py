from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code import CodeOrStr


class WarningModel(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The message that explains the problem with the query."""

    code: Optional[CodeOrStr] = Field(default=UNSET, alias="Code")
    """The code used to show the type of warning for the query."""


class WarningModelDict(TypedDict):
    message: NotRequired[str]
    code: NotRequired[CodeOrStr]
