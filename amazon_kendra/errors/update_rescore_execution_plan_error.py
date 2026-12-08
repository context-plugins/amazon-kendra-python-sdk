from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateRescoreExecutionPlanErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateRescoreExecutionPlanError:
    def map(self, status_code: int, content: bytes) -> UpdateRescoreExecutionPlanErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_rescore_execution_plan_error_mapper: Final[
    ErrorMapper[UpdateRescoreExecutionPlanErrorBody]
] = _UpdateRescoreExecutionPlanError()
