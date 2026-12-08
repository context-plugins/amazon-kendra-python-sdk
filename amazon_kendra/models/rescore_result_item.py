from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RescoreResultItem(SdkBaseModel):
    document_id: Optional[str] = Field(default=UNSET, alias="DocumentId")
    """The identifier of the document from the search service."""

    score: Optional[float] = Field(default=UNSET, alias="Score")
    """The relevancy score or rank that Amazon Kendra Intelligent Ranking gives to the result."""


class RescoreResultItemDict(TypedDict):
    document_id: NotRequired[str]
    score: NotRequired[float]
