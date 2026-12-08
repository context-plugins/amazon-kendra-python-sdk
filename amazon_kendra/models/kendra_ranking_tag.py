from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KendraRankingTag(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key for the tag. Keys are not case sensitive and must be unique."""

    value: str = Field(alias="Value")
    """The value associated with the tag. The value can be an empty string but it can't be null."""


class KendraRankingTagDict(TypedDict):
    key: str
    value: str
