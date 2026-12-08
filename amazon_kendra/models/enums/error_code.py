from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCode(str, Enum):
    """If the Status field is set to FAILED, the ErrorCode field indicates the reason the synchronization failed."""

    INTERNAL_ERROR = "InternalError"
    INVALID_REQUEST = "InvalidRequest"

    __str__ = str.__str__


ErrorCodeOrStr: TypeAlias = Annotated[ErrorCode | str, open_enum_validator(ErrorCode)]
