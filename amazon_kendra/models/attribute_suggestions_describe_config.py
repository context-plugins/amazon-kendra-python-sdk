from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_suggestions_mode import AttributeSuggestionsModeOrStr
from .suggestable_config import SuggestableConfig, SuggestableConfigDict


class AttributeSuggestionsDescribeConfig(SdkBaseModel):
    suggestable_config_list: Optional[list[SuggestableConfig]] = Field(default=UNSET, alias="SuggestableConfigList")
    """The list of fields/attributes that you want to set as suggestible for query suggestions."""

    attribute_suggestions_mode: Optional[AttributeSuggestionsModeOrStr] = Field(
        default=UNSET, alias="AttributeSuggestionsMode"
    )
    """The mode is set to either ACTIVE or INACTIVE. If the Mode for query history is set to ENABLED when calling
    UpdateQuerySuggestionsConfig and AttributeSuggestionsMode to use fields/attributes is set to ACTIVE, and you haven't
    set your SuggestionTypes preference to DOCUMENT_ATTRIBUTES, then Amazon Kendra uses the query history."""


class AttributeSuggestionsDescribeConfigDict(TypedDict):
    suggestable_config_list: NotRequired[list[SuggestableConfigDict]]
    attribute_suggestions_mode: NotRequired[AttributeSuggestionsModeOrStr]
