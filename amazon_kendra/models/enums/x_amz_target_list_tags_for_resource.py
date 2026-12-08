from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTagsForResource(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_LIST_TAGS_FOR_RESOURCE = "AWSKendraFrontendService.ListTagsForResource"

    __str__ = str.__str__


XAmzTargetListTagsForResourceOrStr: TypeAlias = Annotated[
    XAmzTargetListTagsForResource | str, open_enum_validator(XAmzTargetListTagsForResource)
]
