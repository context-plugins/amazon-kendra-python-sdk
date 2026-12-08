from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .suggestion import Suggestion, SuggestionDict


class GetQuerySuggestionsResponse(SdkBaseModel):
    query_suggestions_id: Optional[str] = Field(default=UNSET, alias="QuerySuggestionsId")
    """The identifier for a list of query suggestions for an index."""

    suggestions: Optional[list[Suggestion]] = Field(default=UNSET, alias="Suggestions")
    """A list of query suggestions for an index."""


class GetQuerySuggestionsResponseDict(TypedDict):
    query_suggestions_id: NotRequired[str]
    suggestions: NotRequired[list[SuggestionDict]]
