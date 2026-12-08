from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListExperiences(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_LIST_EXPERIENCES = "AWSKendraFrontendService.ListExperiences"

    __str__ = str.__str__


XAmzTargetListExperiencesOrStr: TypeAlias = Annotated[
    XAmzTargetListExperiences | str, open_enum_validator(XAmzTargetListExperiences)
]
