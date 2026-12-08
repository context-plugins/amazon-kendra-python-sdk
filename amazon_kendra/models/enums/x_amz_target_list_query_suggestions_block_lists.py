from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListQuerySuggestionsBlockLists(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_LIST_QUERY_SUGGESTIONS_BLOCK_LISTS = "AWSKendraFrontendService.ListQuerySuggestionsBlockLists"

    __str__ = str.__str__


XAmzTargetListQuerySuggestionsBlockListsOrStr: TypeAlias = Annotated[
    XAmzTargetListQuerySuggestionsBlockLists | str, open_enum_validator(XAmzTargetListQuerySuggestionsBlockLists)
]
