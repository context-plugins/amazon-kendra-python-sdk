from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDescribeDataSourceResponse(str, Enum):
    """The current status of the data source connector. When the status is ACTIVE the data source is ready to use. When
    the status is FAILED, the ErrorMessage field contains the reason that the data source failed."""

    CREATING = "CREATING"
    DELETING = "DELETING"
    FAILED = "FAILED"
    UPDATING = "UPDATING"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


StatusDescribeDataSourceResponseOrStr: TypeAlias = Annotated[
    StatusDescribeDataSourceResponse | str, open_enum_validator(StatusDescribeDataSourceResponse)
]
