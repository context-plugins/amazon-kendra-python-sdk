from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EditionAwsKendraFrontendServiceOperationsApi(str, Enum):
    """Indicates whether the index is a Enterprise Edition index or a Developer Edition index."""

    DEVELOPER_EDITION = "DEVELOPER_EDITION"
    ENTERPRISE_EDITION = "ENTERPRISE_EDITION"
    GEN_AI_ENTERPRISE_EDITION = "GEN_AI_ENTERPRISE_EDITION"

    __str__ = str.__str__


EditionAwsKendraFrontendServiceOperationsApiOrStr: TypeAlias = Annotated[
    EditionAwsKendraFrontendServiceOperationsApi | str,
    open_enum_validator(EditionAwsKendraFrontendServiceOperationsApi),
]
