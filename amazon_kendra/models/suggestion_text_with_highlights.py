from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .suggestion_highlight import SuggestionHighlight, SuggestionHighlightDict


class SuggestionTextWithHighlights(SdkBaseModel):
    text: Optional[str] = Field(default=UNSET, alias="Text")
    """The query suggestion text to display to the user."""

    highlights: Optional[list[SuggestionHighlight]] = Field(default=UNSET, alias="Highlights")
    """The beginning and end of the query suggestion text that should be highlighted."""


class SuggestionTextWithHighlightsDict(TypedDict):
    text: NotRequired[str]
    highlights: NotRequired[list[SuggestionHighlightDict]]
