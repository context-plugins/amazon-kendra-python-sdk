from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRescoreExecutionPlans(str, Enum):
    AWS_KENDRA_RERANKING_FRONTEND_SERVICE_LIST_RESCORE_EXECUTION_PLANS = "AWSKendraRerankingFrontendService.ListRescoreExecutionPlans"

    __str__ = str.__str__


XAmzTargetListRescoreExecutionPlansOrStr: TypeAlias = Annotated[
    XAmzTargetListRescoreExecutionPlans | str, open_enum_validator(XAmzTargetListRescoreExecutionPlans)
]
