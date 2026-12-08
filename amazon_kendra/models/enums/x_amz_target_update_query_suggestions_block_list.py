from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateQuerySuggestionsBlockList(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_UPDATE_QUERY_SUGGESTIONS_BLOCK_LIST = "AWSKendraFrontendService.UpdateQuerySuggestionsBlockList"

    __str__ = str.__str__


XAmzTargetUpdateQuerySuggestionsBlockListOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateQuerySuggestionsBlockList | str, open_enum_validator(XAmzTargetUpdateQuerySuggestionsBlockList)
]
