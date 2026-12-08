from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SuggestionHighlight(SdkBaseModel):
    begin_offset: Optional[int] = Field(default=UNSET, alias="BeginOffset")
    """The zero-based location in the response string where the highlight starts."""

    end_offset: Optional[int] = Field(default=UNSET, alias="EndOffset")
    """The zero-based location in the response string where the highlight ends."""


class SuggestionHighlightDict(TypedDict):
    begin_offset: NotRequired[int]
    end_offset: NotRequired[int]
