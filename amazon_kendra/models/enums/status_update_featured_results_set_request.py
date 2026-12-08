from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateFeaturedResultsSetRequest(str, Enum):
    """You can set the status to ACTIVE or INACTIVE. When the value is ACTIVE, featured results are ready for use. You
    can still configure your settings before setting the status to ACTIVE. The queries you specify for featured results
    must be unique per featured results set for each index, whether the status is ACTIVE or INACTIVE."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusUpdateFeaturedResultsSetRequestOrStr: TypeAlias = Annotated[
    StatusUpdateFeaturedResultsSetRequest | str, open_enum_validator(StatusUpdateFeaturedResultsSetRequest)
]
