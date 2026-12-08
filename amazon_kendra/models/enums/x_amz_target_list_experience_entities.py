from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListExperienceEntities(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_LIST_EXPERIENCE_ENTITIES = "AWSKendraFrontendService.ListExperienceEntities"

    __str__ = str.__str__


XAmzTargetListExperienceEntitiesOrStr: TypeAlias = Annotated[
    XAmzTargetListExperienceEntities | str, open_enum_validator(XAmzTargetListExperienceEntities)
]
