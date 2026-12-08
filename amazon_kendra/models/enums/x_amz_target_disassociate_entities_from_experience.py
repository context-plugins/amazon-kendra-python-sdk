from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateEntitiesFromExperience(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DISASSOCIATE_ENTITIES_FROM_EXPERIENCE = "AWSKendraFrontendService.DisassociateEntitiesFromExperience"

    __str__ = str.__str__


XAmzTargetDisassociateEntitiesFromExperienceOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateEntitiesFromExperience | str,
    open_enum_validator(XAmzTargetDisassociateEntitiesFromExperience),
]
