from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListRescoreExecutionPlansErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListRescoreExecutionPlansError:
    def map(self, status_code: int, content: bytes) -> ListRescoreExecutionPlansErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_rescore_execution_plans_error_mapper: Final[
    ErrorMapper[ListRescoreExecutionPlansErrorBody]
] = _ListRescoreExecutionPlansError()
