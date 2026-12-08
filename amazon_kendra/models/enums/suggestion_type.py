from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SuggestionType(str, Enum):
    QUERY = "QUERY"
    DOCUMENT_ATTRIBUTES = "DOCUMENT_ATTRIBUTES"

    __str__ = str.__str__


SuggestionTypeOrStr: TypeAlias = Annotated[SuggestionType | str, open_enum_validator(SuggestionType)]
