from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCodeBatchGetDocumentStatusResponseError(str, Enum):
    """Indicates the source of the error."""

    INTERNAL_ERROR = "InternalError"
    INVALID_REQUEST = "InvalidRequest"

    __str__ = str.__str__


ErrorCodeBatchGetDocumentStatusResponseErrorOrStr: TypeAlias = Annotated[
    ErrorCodeBatchGetDocumentStatusResponseError | str,
    open_enum_validator(ErrorCodeBatchGetDocumentStatusResponseError),
]
