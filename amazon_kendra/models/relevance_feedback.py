from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.relevance_value import RelevanceValueOrStr


class RelevanceFeedback(SdkBaseModel):
    result_id: str = Field(alias="ResultId")
    """The identifier of the search result that the user provided relevance feedback for."""

    relevance_value: RelevanceValueOrStr = Field(alias="RelevanceValue")
    """Whether the document was relevant or not relevant to the search."""


class RelevanceFeedbackDict(TypedDict):
    result_id: str
    relevance_value: RelevanceValueOrStr
