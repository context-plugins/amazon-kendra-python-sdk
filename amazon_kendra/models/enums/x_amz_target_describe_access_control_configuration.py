from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAccessControlConfiguration(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_ACCESS_CONTROL_CONFIGURATION = "AWSKendraFrontendService.DescribeAccessControlConfiguration"

    __str__ = str.__str__


XAmzTargetDescribeAccessControlConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAccessControlConfiguration | str,
    open_enum_validator(XAmzTargetDescribeAccessControlConfiguration),
]
