from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_suggestions_get_config import AttributeSuggestionsGetConfig, AttributeSuggestionsGetConfigDict
from .enums.suggestion_type import SuggestionTypeOrStr


class GetQuerySuggestionsRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index you want to get query suggestions from."""

    query_text: str = Field(alias="QueryText")
    """The text of a user's query to generate query suggestions. A query is suggested if the query prefix matches what a
    user starts to type as their query. Amazon Kendra does not show any suggestions if a user types fewer than two
    characters or more than 60 characters. A query must also have at least one search result and contain at least one
    word of more than four characters."""

    max_suggestions_count: Optional[int] = Field(default=UNSET, alias="MaxSuggestionsCount")
    """The maximum number of query suggestions you want to show to your users."""

    suggestion_types: Optional[list[SuggestionTypeOrStr]] = Field(default=UNSET, alias="SuggestionTypes")
    """The suggestions type to base query suggestions on. The suggestion types are query history or document
    fields/attributes. You can set one type or the other. If you set query history as your suggestions type, Amazon
    Kendra suggests queries relevant to your users based on popular queries in the query history. If you set document
    fields/attributes as your suggestions type, Amazon Kendra suggests queries relevant to your users based on the
    contents of document fields."""

    attribute_suggestions_config: Optional[AttributeSuggestionsGetConfig] = Field(
        default=UNSET, alias="AttributeSuggestionsConfig"
    )


class GetQuerySuggestionsRequestDict(TypedDict):
    index_id: str
    query_text: str
    max_suggestions_count: NotRequired[int]
    suggestion_types: NotRequired[list[SuggestionTypeOrStr]]
    attribute_suggestions_config: NotRequired[AttributeSuggestionsGetConfigDict]
