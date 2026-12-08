from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteExperience(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DELETE_EXPERIENCE = "AWSKendraFrontendService.DeleteExperience"

    __str__ = str.__str__


XAmzTargetDeleteExperienceOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteExperience | str, open_enum_validator(XAmzTargetDeleteExperience)
]
