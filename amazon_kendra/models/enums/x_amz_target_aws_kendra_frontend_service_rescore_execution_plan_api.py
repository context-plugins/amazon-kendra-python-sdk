from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApi(str, Enum):
    AWS_KENDRA_RERANKING_FRONTEND_SERVICE_CREATE_RESCORE_EXECUTION_PLAN = "AWSKendraRerankingFrontendService.CreateRescoreExecutionPlan"

    __str__ = str.__str__


XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApi | str,
    open_enum_validator(XAmzTargetAwsKendraFrontendServiceRescoreExecutionPlanApi),
]
