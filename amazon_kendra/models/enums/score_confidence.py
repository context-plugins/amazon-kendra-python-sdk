from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScoreConfidence(str, Enum):
    """A relative ranking for how relevant the response is to the query."""

    VERY_HIGH = "VERY_HIGH"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    NOT_AVAILABLE = "NOT_AVAILABLE"

    __str__ = str.__str__


ScoreConfidenceOrStr: TypeAlias = Annotated[ScoreConfidence | str, open_enum_validator(ScoreConfidence)]
