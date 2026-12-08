from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFeaturedResultsSet(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_FEATURED_RESULTS_SET = "AWSKendraFrontendService.DescribeFeaturedResultsSet"

    __str__ = str.__str__


XAmzTargetDescribeFeaturedResultsSetOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFeaturedResultsSet | str, open_enum_validator(XAmzTargetDescribeFeaturedResultsSet)
]
