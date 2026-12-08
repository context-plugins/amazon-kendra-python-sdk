from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApi(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_CREATE_QUERY_SUGGESTIONS_BLOCK_LIST = "AWSKendraFrontendService.CreateQuerySuggestionsBlockList"

    __str__ = str.__str__


XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApi | str,
    open_enum_validator(XAmzTargetAwsKendraFrontendServiceQuerySuggestionsBlockListApi),
]
