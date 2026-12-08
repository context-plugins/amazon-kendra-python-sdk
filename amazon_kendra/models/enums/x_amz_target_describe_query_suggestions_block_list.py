from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeQuerySuggestionsBlockList(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_QUERY_SUGGESTIONS_BLOCK_LIST = "AWSKendraFrontendService.DescribeQuerySuggestionsBlockList"

    __str__ = str.__str__


XAmzTargetDescribeQuerySuggestionsBlockListOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeQuerySuggestionsBlockList | str, open_enum_validator(XAmzTargetDescribeQuerySuggestionsBlockList)
]
