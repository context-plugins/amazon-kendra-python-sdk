from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SuggestableConfig(SdkBaseModel):
    attribute_name: Optional[str] = Field(default=UNSET, alias="AttributeName")
    """The name of the document field/attribute."""

    suggestable: Optional[bool] = Field(default=UNSET, alias="Suggestable")
    """TRUE means the document field/attribute is suggestible, so the contents within the field can be used for query
    suggestions."""


class SuggestableConfigDict(TypedDict):
    attribute_name: NotRequired[str]
    suggestable: NotRequired[bool]
