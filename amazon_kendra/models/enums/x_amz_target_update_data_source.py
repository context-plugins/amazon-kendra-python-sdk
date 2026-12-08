from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDataSource(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_UPDATE_DATA_SOURCE = "AWSKendraFrontendService.UpdateDataSource"

    __str__ = str.__str__


XAmzTargetUpdateDataSourceOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDataSource | str, open_enum_validator(XAmzTargetUpdateDataSource)
]
