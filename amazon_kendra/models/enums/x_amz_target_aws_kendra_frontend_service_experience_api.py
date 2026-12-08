from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKendraFrontendServiceExperienceApi(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_CREATE_EXPERIENCE = "AWSKendraFrontendService.CreateExperience"

    __str__ = str.__str__


XAmzTargetAwsKendraFrontendServiceExperienceApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKendraFrontendServiceExperienceApi | str,
    open_enum_validator(XAmzTargetAwsKendraFrontendServiceExperienceApi),
]
