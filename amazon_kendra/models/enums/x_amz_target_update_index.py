from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateIndex(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_UPDATE_INDEX = "AWSKendraFrontendService.UpdateIndex"

    __str__ = str.__str__


XAmzTargetUpdateIndexOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateIndex | str, open_enum_validator(XAmzTargetUpdateIndex)
]
