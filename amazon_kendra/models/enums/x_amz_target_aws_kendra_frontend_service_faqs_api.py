from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKendraFrontendServiceFaqsApi(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_CREATE_FAQ = "AWSKendraFrontendService.CreateFaq"

    __str__ = str.__str__


XAmzTargetAwsKendraFrontendServiceFaqsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKendraFrontendServiceFaqsApi | str, open_enum_validator(XAmzTargetAwsKendraFrontendServiceFaqsApi)
]
