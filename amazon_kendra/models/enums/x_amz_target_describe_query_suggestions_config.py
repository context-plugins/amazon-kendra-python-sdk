from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeQuerySuggestionsConfig(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_QUERY_SUGGESTIONS_CONFIG = "AWSKendraFrontendService.DescribeQuerySuggestionsConfig"

    __str__ = str.__str__


XAmzTargetDescribeQuerySuggestionsConfigOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeQuerySuggestionsConfig | str, open_enum_validator(XAmzTargetDescribeQuerySuggestionsConfig)
]
