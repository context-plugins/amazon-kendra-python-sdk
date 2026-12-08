from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteQuerySuggestionsBlockList(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DELETE_QUERY_SUGGESTIONS_BLOCK_LIST = "AWSKendraFrontendService.DeleteQuerySuggestionsBlockList"

    __str__ = str.__str__


XAmzTargetDeleteQuerySuggestionsBlockListOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteQuerySuggestionsBlockList | str, open_enum_validator(XAmzTargetDeleteQuerySuggestionsBlockList)
]
