from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAssociatePersonasToEntities(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_ASSOCIATE_PERSONAS_TO_ENTITIES = "AWSKendraFrontendService.AssociatePersonasToEntities"

    __str__ = str.__str__


XAmzTargetAssociatePersonasToEntitiesOrStr: TypeAlias = Annotated[
    XAmzTargetAssociatePersonasToEntities | str, open_enum_validator(XAmzTargetAssociatePersonasToEntities)
]
