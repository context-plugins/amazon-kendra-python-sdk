from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.score_confidence import ScoreConfidenceOrStr


class ScoreAttributes(SdkBaseModel):
    score_confidence: Optional[ScoreConfidenceOrStr] = Field(default=UNSET, alias="ScoreConfidence")
    """A relative ranking for how relevant the response is to the query."""


class ScoreAttributesDict(TypedDict):
    score_confidence: NotRequired[ScoreConfidenceOrStr]
