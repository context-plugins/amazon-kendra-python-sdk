from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateRescoreExecutionPlan(str, Enum):
    AWS_KENDRA_RERANKING_FRONTEND_SERVICE_UPDATE_RESCORE_EXECUTION_PLAN = "AWSKendraRerankingFrontendService.UpdateRescoreExecutionPlan"

    __str__ = str.__str__


XAmzTargetUpdateRescoreExecutionPlanOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateRescoreExecutionPlan | str, open_enum_validator(XAmzTargetUpdateRescoreExecutionPlan)
]
