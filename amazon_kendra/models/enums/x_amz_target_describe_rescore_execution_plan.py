from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRescoreExecutionPlan(str, Enum):
    AWS_KENDRA_RERANKING_FRONTEND_SERVICE_DESCRIBE_RESCORE_EXECUTION_PLAN = "AWSKendraRerankingFrontendService.DescribeRescoreExecutionPlan"

    __str__ = str.__str__


XAmzTargetDescribeRescoreExecutionPlanOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRescoreExecutionPlan | str, open_enum_validator(XAmzTargetDescribeRescoreExecutionPlan)
]
