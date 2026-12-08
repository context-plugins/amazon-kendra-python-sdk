from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopDataSourceSyncJobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopDataSourceSyncJobError:
    def map(self, status_code: int, content: bytes) -> StopDataSourceSyncJobErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_data_source_sync_job_error_mapper: Final[
    ErrorMapper[StopDataSourceSyncJobErrorBody]
] = _StopDataSourceSyncJobError()
