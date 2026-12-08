from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateFeaturedResultsSet(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_CREATE_FEATURED_RESULTS_SET = "AWSKendraFrontendService.CreateFeaturedResultsSet"

    __str__ = str.__str__


XAmzTargetCreateFeaturedResultsSetOrStr: TypeAlias = Annotated[
    XAmzTargetCreateFeaturedResultsSet | str, open_enum_validator(XAmzTargetCreateFeaturedResultsSet)
]
