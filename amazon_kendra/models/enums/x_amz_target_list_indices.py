from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListIndices(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_LIST_INDICES = "AWSKendraFrontendService.ListIndices"

    __str__ = str.__str__


XAmzTargetListIndicesOrStr: TypeAlias = Annotated[
    XAmzTargetListIndices | str, open_enum_validator(XAmzTargetListIndices)
]
