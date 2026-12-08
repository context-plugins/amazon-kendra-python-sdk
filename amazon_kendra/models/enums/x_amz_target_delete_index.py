from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteIndex(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DELETE_INDEX = "AWSKendraFrontendService.DeleteIndex"

    __str__ = str.__str__


XAmzTargetDeleteIndexOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteIndex | str, open_enum_validator(XAmzTargetDeleteIndex)
]
