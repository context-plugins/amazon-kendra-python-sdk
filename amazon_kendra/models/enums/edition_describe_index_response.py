from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EditionDescribeIndexResponse(str, Enum):
    """The Amazon Kendra edition used for the index. You decide the edition when you create the index."""

    DEVELOPER_EDITION = "DEVELOPER_EDITION"
    ENTERPRISE_EDITION = "ENTERPRISE_EDITION"
    GEN_AI_ENTERPRISE_EDITION = "GEN_AI_ENTERPRISE_EDITION"

    __str__ = str.__str__


EditionDescribeIndexResponseOrStr: TypeAlias = Annotated[
    EditionDescribeIndexResponse | str, open_enum_validator(EditionDescribeIndexResponse)
]
