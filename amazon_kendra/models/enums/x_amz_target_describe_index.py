from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeIndex(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_INDEX = "AWSKendraFrontendService.DescribeIndex"

    __str__ = str.__str__


XAmzTargetDescribeIndexOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeIndex | str, open_enum_validator(XAmzTargetDescribeIndex)
]
