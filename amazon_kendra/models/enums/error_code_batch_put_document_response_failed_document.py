from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCodeBatchPutDocumentResponseFailedDocument(str, Enum):
    """The type of error that caused the document to fail to be indexed."""

    INTERNAL_ERROR = "InternalError"
    INVALID_REQUEST = "InvalidRequest"

    __str__ = str.__str__


ErrorCodeBatchPutDocumentResponseFailedDocumentOrStr: TypeAlias = Annotated[
    ErrorCodeBatchPutDocumentResponseFailedDocument | str,
    open_enum_validator(ErrorCodeBatchPutDocumentResponseFailedDocument),
]
