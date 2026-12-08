from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_filter import AttributeFilter, AttributeFilterDict
from .user_context import UserContext, UserContextDict


class AttributeSuggestionsGetConfig(SdkBaseModel):
    suggestion_attributes: Optional[list[str]] = Field(default=UNSET, alias="SuggestionAttributes")
    """The list of document field/attribute keys or field names to use for query suggestions. If the content within any
    of the fields match what your user starts typing as their query, then the field content is returned as a query
    suggestion."""

    additional_response_attributes: Optional[list[str]] = Field(default=UNSET, alias="AdditionalResponseAttributes")
    """The list of additional document field/attribute keys or field names to include in the response. You can use
    additional fields to provide extra information in the response. Additional fields are not used to based suggestions
    on."""

    attribute_filter: Optional[AttributeFilter] = Field(default=UNSET, alias="AttributeFilter")
    user_context: Optional[UserContext] = Field(default=UNSET, alias="UserContext")


class AttributeSuggestionsGetConfigDict(TypedDict):
    suggestion_attributes: NotRequired[list[str]]
    additional_response_attributes: NotRequired[list[str]]
    attribute_filter: NotRequired[AttributeFilterDict]
    user_context: NotRequired[UserContextDict]
