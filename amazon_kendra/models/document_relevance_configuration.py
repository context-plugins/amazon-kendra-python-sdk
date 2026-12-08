from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .relevance import Relevance, RelevanceDict


class DocumentRelevanceConfiguration(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the index field."""

    relevance: Relevance = Field(alias="Relevance")


class DocumentRelevanceConfigurationDict(TypedDict):
    name: str
    relevance: RelevanceDict
