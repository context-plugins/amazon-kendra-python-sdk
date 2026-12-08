from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeUpdateQuerySuggestionsConfigRequest(str, Enum):
    """Set the mode to ENABLED or LEARN_ONLY. By default, Amazon Kendra enables query suggestions. LEARN_ONLY mode
    allows you to turn off query suggestions. You can to update this at any time. In LEARN_ONLY mode, Amazon Kendra
    continues to learn from new queries to keep suggestions up to date for when you are ready to switch to ENABLED mode
    again."""

    ENABLED = "ENABLED"
    LEARN_ONLY = "LEARN_ONLY"

    __str__ = str.__str__


ModeUpdateQuerySuggestionsConfigRequestOrStr: TypeAlias = Annotated[
    ModeUpdateQuerySuggestionsConfigRequest | str, open_enum_validator(ModeUpdateQuerySuggestionsConfigRequest)
]
