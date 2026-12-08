from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAssociateEntitiesToExperience(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_ASSOCIATE_ENTITIES_TO_EXPERIENCE = "AWSKendraFrontendService.AssociateEntitiesToExperience"

    __str__ = str.__str__


XAmzTargetAssociateEntitiesToExperienceOrStr: TypeAlias = Annotated[
    XAmzTargetAssociateEntitiesToExperience | str, open_enum_validator(XAmzTargetAssociateEntitiesToExperience)
]
