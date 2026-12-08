from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListEntityPersonas(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_LIST_ENTITY_PERSONAS = "AWSKendraFrontendService.ListEntityPersonas"

    __str__ = str.__str__


XAmzTargetListEntityPersonasOrStr: TypeAlias = Annotated[
    XAmzTargetListEntityPersonas | str, open_enum_validator(XAmzTargetListEntityPersonas)
]
