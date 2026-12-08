from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCodeAwsKendraFrontendServiceDocumentsApi(str, Enum):
    """The error code for why the document couldn't be removed from the index."""

    INTERNAL_ERROR = "InternalError"
    INVALID_REQUEST = "InvalidRequest"

    __str__ = str.__str__


ErrorCodeAwsKendraFrontendServiceDocumentsApiOrStr: TypeAlias = Annotated[
    ErrorCodeAwsKendraFrontendServiceDocumentsApi | str,
    open_enum_validator(ErrorCodeAwsKendraFrontendServiceDocumentsApi),
]
