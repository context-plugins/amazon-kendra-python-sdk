from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeSuggestionsMode(str, Enum):
    """The mode is set to either ACTIVE or INACTIVE. If the Mode for query history is set to ENABLED when calling
    UpdateQuerySuggestionsConfig and AttributeSuggestionsMode to use fields/attributes is set to ACTIVE, and you haven't
    set your SuggestionTypes preference to DOCUMENT_ATTRIBUTES, then Amazon Kendra uses the query history."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


AttributeSuggestionsModeOrStr: TypeAlias = Annotated[
    AttributeSuggestionsMode | str, open_enum_validator(AttributeSuggestionsMode)
]
