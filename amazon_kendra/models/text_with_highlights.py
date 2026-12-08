from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .highlight import Highlight, HighlightDict


class TextWithHighlights(SdkBaseModel):
    text: Optional[str] = Field(default=UNSET, alias="Text")
    """The text to display to the user."""

    highlights: Optional[list[Highlight]] = Field(default=UNSET, alias="Highlights")
    """The beginning and end of the text that should be highlighted."""


class TextWithHighlightsDict(TypedDict):
    text: NotRequired[str]
    highlights: NotRequired[list[HighlightDict]]
