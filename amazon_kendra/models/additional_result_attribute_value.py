from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .text_with_highlights import TextWithHighlights, TextWithHighlightsDict


class AdditionalResultAttributeValue(SdkBaseModel):
    text_with_highlights_value: Optional[TextWithHighlights] = Field(default=UNSET, alias="TextWithHighlightsValue")


class AdditionalResultAttributeValueDict(TypedDict):
    text_with_highlights_value: NotRequired[TextWithHighlightsDict]
