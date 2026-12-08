from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteRescoreExecutionPlan(str, Enum):
    AWS_KENDRA_RERANKING_FRONTEND_SERVICE_DELETE_RESCORE_EXECUTION_PLAN = "AWSKendraRerankingFrontendService.DeleteRescoreExecutionPlan"

    __str__ = str.__str__


XAmzTargetDeleteRescoreExecutionPlanOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteRescoreExecutionPlan | str, open_enum_validator(XAmzTargetDeleteRescoreExecutionPlan)
]
