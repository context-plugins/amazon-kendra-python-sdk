from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeRescoreExecutionPlanErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeRescoreExecutionPlanError:
    def map(self, status_code: int, content: bytes) -> DescribeRescoreExecutionPlanErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_rescore_execution_plan_error_mapper: Final[
    ErrorMapper[DescribeRescoreExecutionPlanErrorBody]
] = _DescribeRescoreExecutionPlanError()
