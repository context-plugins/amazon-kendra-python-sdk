from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Mode(str, Enum):
    """Whether query suggestions are currently in ENABLED mode or LEARN_ONLY mode. By default, Amazon Kendra enables
    query suggestions.LEARN_ONLY turns off query suggestions for your users. You can change the mode using the
    UpdateQuerySuggestionsConfig API."""

    ENABLED = "ENABLED"
    LEARN_ONLY = "LEARN_ONLY"

    __str__ = str.__str__


ModeOrStr: TypeAlias = Annotated[Mode | str, open_enum_validator(Mode)]
