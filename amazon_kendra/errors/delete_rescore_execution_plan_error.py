from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteRescoreExecutionPlanErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteRescoreExecutionPlanError:
    def map(self, status_code: int, content: bytes) -> DeleteRescoreExecutionPlanErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_rescore_execution_plan_error_mapper: Final[
    ErrorMapper[DeleteRescoreExecutionPlanErrorBody]
] = _DeleteRescoreExecutionPlanError()
