from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDataSourceSyncJobsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDataSourceSyncJobsError:
    def map(self, status_code: int, content: bytes) -> ListDataSourceSyncJobsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_data_source_sync_jobs_error_mapper: Final[
    ErrorMapper[ListDataSourceSyncJobsErrorBody]
] = _ListDataSourceSyncJobsError()
