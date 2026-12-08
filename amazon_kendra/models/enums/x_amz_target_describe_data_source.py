from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDataSource(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_DATA_SOURCE = "AWSKendraFrontendService.DescribeDataSource"

    __str__ = str.__str__


XAmzTargetDescribeDataSourceOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDataSource | str, open_enum_validator(XAmzTargetDescribeDataSource)
]
