from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key for the tag. Keys are not case sensitive and must be unique for the index, FAQ, data source, or other
    resource."""

    value: str = Field(alias="Value")
    """The value associated with the tag. The value may be an empty string but it can't be null."""


class TagModelDict(TypedDict):
    key: str
    value: str
