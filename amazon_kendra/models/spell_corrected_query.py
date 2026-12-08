from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .correction import Correction, CorrectionDict


class SpellCorrectedQuery(SdkBaseModel):
    suggested_query_text: Optional[str] = Field(default=UNSET, alias="SuggestedQueryText")
    """The query with the suggested spell corrections."""

    corrections: Optional[list[Correction]] = Field(default=UNSET, alias="Corrections")
    """The corrected misspelled word or words in a query."""


class SpellCorrectedQueryDict(TypedDict):
    suggested_query_text: NotRequired[str]
    corrections: NotRequired[list[CorrectionDict]]
