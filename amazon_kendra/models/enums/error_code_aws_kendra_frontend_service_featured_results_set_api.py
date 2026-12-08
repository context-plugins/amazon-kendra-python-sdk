from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCodeAwsKendraFrontendServiceFeaturedResultsSetApi(str, Enum):
    """The error code for why the set of featured results couldn't be removed from the index."""

    INTERNAL_ERROR = "InternalError"
    INVALID_REQUEST = "InvalidRequest"

    __str__ = str.__str__


ErrorCodeAwsKendraFrontendServiceFeaturedResultsSetApiOrStr: TypeAlias = Annotated[
    ErrorCodeAwsKendraFrontendServiceFeaturedResultsSetApi | str,
    open_enum_validator(ErrorCodeAwsKendraFrontendServiceFeaturedResultsSetApi),
]
