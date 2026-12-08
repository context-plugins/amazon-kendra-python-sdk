from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApi(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_BATCH_DELETE_FEATURED_RESULTS_SET = "AWSKendraFrontendService.BatchDeleteFeaturedResultsSet"

    __str__ = str.__str__


XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApi | str,
    open_enum_validator(XAmzTargetAwsKendraFrontendServiceFeaturedResultsSetApi),
]
