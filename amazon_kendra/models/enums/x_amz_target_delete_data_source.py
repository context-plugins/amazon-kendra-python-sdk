from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDataSource(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DELETE_DATA_SOURCE = "AWSKendraFrontendService.DeleteDataSource"

    __str__ = str.__str__


XAmzTargetDeleteDataSourceOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDataSource | str, open_enum_validator(XAmzTargetDeleteDataSource)
]
