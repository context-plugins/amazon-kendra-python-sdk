from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_suggestions_mode_attribute_suggestions_update_config import (
    AttributeSuggestionsModeAttributeSuggestionsUpdateConfigOrStr,
)
from .suggestable_config import SuggestableConfig, SuggestableConfigDict


class AttributeSuggestionsUpdateConfig(SdkBaseModel):
    suggestable_config_list: Optional[list[SuggestableConfig]] = Field(default=UNSET, alias="SuggestableConfigList")
    """The list of fields/attributes that you want to set as suggestible for query suggestions."""

    attribute_suggestions_mode: Optional[AttributeSuggestionsModeAttributeSuggestionsUpdateConfigOrStr] = Field(
        default=UNSET, alias="AttributeSuggestionsMode"
    )
    """You can set the mode to ACTIVE or INACTIVE. You must also set SuggestionTypes as either QUERY or
    DOCUMENT_ATTRIBUTES and then call GetQuerySuggestions. If Mode to use query history is set to ENABLED when calling
    UpdateQuerySuggestionsConfig and AttributeSuggestionsMode to use fields/attributes is set to ACTIVE, and you haven't
    set your SuggestionTypes preference to DOCUMENT_ATTRIBUTES, then Amazon Kendra uses the query history."""


class AttributeSuggestionsUpdateConfigDict(TypedDict):
    suggestable_config_list: NotRequired[list[SuggestableConfigDict]]
    attribute_suggestions_mode: NotRequired[AttributeSuggestionsModeAttributeSuggestionsUpdateConfigOrStr]
