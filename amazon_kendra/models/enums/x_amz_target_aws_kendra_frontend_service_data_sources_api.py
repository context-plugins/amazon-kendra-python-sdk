from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKendraFrontendServiceDataSourcesApi(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_CREATE_DATA_SOURCE = "AWSKendraFrontendService.CreateDataSource"

    __str__ = str.__str__


XAmzTargetAwsKendraFrontendServiceDataSourcesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKendraFrontendServiceDataSourcesApi | str,
    open_enum_validator(XAmzTargetAwsKendraFrontendServiceDataSourcesApi),
]
