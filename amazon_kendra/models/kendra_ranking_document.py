from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KendraRankingDocument(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the document from the search service."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The optional group identifier of the document from the search service. Documents with the same group identifier
    are grouped together and processed as one document within the service."""

    title: Optional[str] = Field(default=UNSET, alias="Title")
    """The title of the search service's document."""

    body: Optional[str] = Field(default=UNSET, alias="Body")
    """The body text of the search service's document."""

    tokenized_title: Optional[list[str]] = Field(default=UNSET, alias="TokenizedTitle")
    """The title of the search service's document represented as a list of tokens or words. You must choose to provide
    Title or TokenizedTitle. You cannot provide both."""

    tokenized_body: Optional[list[str]] = Field(default=UNSET, alias="TokenizedBody")
    """The body text of the search service's document represented as a list of tokens or words. You must choose to
    provide Body or TokenizedBody. You cannot provide both."""

    original_score: float = Field(alias="OriginalScore")
    """The original document score or rank from the search service. Amazon Kendra Intelligent Ranking gives the document
    a new score or rank based on its intelligent search algorithms."""


class KendraRankingDocumentDict(TypedDict):
    id: str
    group_id: NotRequired[str]
    title: NotRequired[str]
    body: NotRequired[str]
    tokenized_title: NotRequired[list[str]]
    tokenized_body: NotRequired[list[str]]
    original_score: float
