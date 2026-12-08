from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsKendraFrontendServiceExperienceApi(str, Enum):
    """The current processing status of your Amazon Kendra experience. When the status is ACTIVE, your Amazon Kendra
    experience is ready to use. When the status is FAILED, the ErrorMessage field contains the reason that this
    failed."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAwsKendraFrontendServiceExperienceApiOrStr: TypeAlias = Annotated[
    StatusAwsKendraFrontendServiceExperienceApi | str, open_enum_validator(StatusAwsKendraFrontendServiceExperienceApi)
]
