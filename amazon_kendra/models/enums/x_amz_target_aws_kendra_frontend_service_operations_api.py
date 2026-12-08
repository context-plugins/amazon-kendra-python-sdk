from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKendraFrontendServiceOperationsApi(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_CLEAR_QUERY_SUGGESTIONS = "AWSKendraFrontendService.ClearQuerySuggestions"

    __str__ = str.__str__


XAmzTargetAwsKendraFrontendServiceOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKendraFrontendServiceOperationsApi | str,
    open_enum_validator(XAmzTargetAwsKendraFrontendServiceOperationsApi),
]
