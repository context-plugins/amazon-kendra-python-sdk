from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKendraFrontendServiceIndexesApi(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_CREATE_INDEX = "AWSKendraFrontendService.CreateIndex"

    __str__ = str.__str__


XAmzTargetAwsKendraFrontendServiceIndexesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKendraFrontendServiceIndexesApi | str,
    open_enum_validator(XAmzTargetAwsKendraFrontendServiceIndexesApi),
]
