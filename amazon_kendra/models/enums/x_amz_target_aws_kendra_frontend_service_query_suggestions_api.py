from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApi(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_GET_QUERY_SUGGESTIONS = "AWSKendraFrontendService.GetQuerySuggestions"

    __str__ = str.__str__


XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApi | str,
    open_enum_validator(XAmzTargetAwsKendraFrontendServiceQuerySuggestionsApi),
]
