from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateQuerySuggestionsConfig(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_UPDATE_QUERY_SUGGESTIONS_CONFIG = "AWSKendraFrontendService.UpdateQuerySuggestionsConfig"

    __str__ = str.__str__


XAmzTargetUpdateQuerySuggestionsConfigOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateQuerySuggestionsConfig | str, open_enum_validator(XAmzTargetUpdateQuerySuggestionsConfig)
]
