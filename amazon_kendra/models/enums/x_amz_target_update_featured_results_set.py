from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateFeaturedResultsSet(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_UPDATE_FEATURED_RESULTS_SET = "AWSKendraFrontendService.UpdateFeaturedResultsSet"

    __str__ = str.__str__


XAmzTargetUpdateFeaturedResultsSetOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateFeaturedResultsSet | str, open_enum_validator(XAmzTargetUpdateFeaturedResultsSet)
]
