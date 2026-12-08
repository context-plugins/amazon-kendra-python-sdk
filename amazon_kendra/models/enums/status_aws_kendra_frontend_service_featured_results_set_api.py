from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsKendraFrontendServiceFeaturedResultsSetApi(str, Enum):
    """The current status of the set of featured results. When the value is ACTIVE, featured results are ready for use.
    You can still configure your settings before setting the status to ACTIVE. You can set the status to ACTIVE or
    INACTIVE using the UpdateFeaturedResultsSet API. The queries you specify for featured results must be unique per
    featured results set for each index, whether the status is ACTIVE or INACTIVE."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusAwsKendraFrontendServiceFeaturedResultsSetApiOrStr: TypeAlias = Annotated[
    StatusAwsKendraFrontendServiceFeaturedResultsSetApi | str,
    open_enum_validator(StatusAwsKendraFrontendServiceFeaturedResultsSetApi),
]
