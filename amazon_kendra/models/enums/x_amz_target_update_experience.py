from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateExperience(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_UPDATE_EXPERIENCE = "AWSKendraFrontendService.UpdateExperience"

    __str__ = str.__str__


XAmzTargetUpdateExperienceOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateExperience | str, open_enum_validator(XAmzTargetUpdateExperience)
]
