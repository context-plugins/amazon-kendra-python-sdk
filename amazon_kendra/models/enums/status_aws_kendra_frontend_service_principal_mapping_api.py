from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsKendraFrontendServicePrincipalMappingApi(str, Enum):
    """The current processing status of actions for mapping users to their groups. The status can be either PROCESSING,
    SUCCEEDED, DELETING, DELETED, or FAILED."""

    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"
    PROCESSING = "PROCESSING"
    DELETING = "DELETING"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusAwsKendraFrontendServicePrincipalMappingApiOrStr: TypeAlias = Annotated[
    StatusAwsKendraFrontendServicePrincipalMappingApi | str,
    open_enum_validator(StatusAwsKendraFrontendServicePrincipalMappingApi),
]
