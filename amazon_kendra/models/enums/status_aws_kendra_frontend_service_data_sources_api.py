from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsKendraFrontendServiceDataSourcesApi(str, Enum):
    """The status of the data source. When the status is ACTIVE the data source is ready to use."""

    CREATING = "CREATING"
    DELETING = "DELETING"
    FAILED = "FAILED"
    UPDATING = "UPDATING"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


StatusAwsKendraFrontendServiceDataSourcesApiOrStr: TypeAlias = Annotated[
    StatusAwsKendraFrontendServiceDataSourcesApi | str,
    open_enum_validator(StatusAwsKendraFrontendServiceDataSourcesApi),
]
