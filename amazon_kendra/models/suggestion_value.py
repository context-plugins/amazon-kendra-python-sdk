from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .suggestion_text_with_highlights import SuggestionTextWithHighlights, SuggestionTextWithHighlightsDict


class SuggestionValue(SdkBaseModel):
    text: Optional[SuggestionTextWithHighlights] = Field(default=UNSET, alias="Text")


class SuggestionValueDict(TypedDict):
    text: NotRequired[SuggestionTextWithHighlightsDict]
