from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociatePersonasFromEntities(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DISASSOCIATE_PERSONAS_FROM_ENTITIES = "AWSKendraFrontendService.DisassociatePersonasFromEntities"

    __str__ = str.__str__


XAmzTargetDisassociatePersonasFromEntitiesOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociatePersonasFromEntities | str, open_enum_validator(XAmzTargetDisassociatePersonasFromEntities)
]
