from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListDataSourceSyncJobs2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListDataSourceSyncJobs2Error:
    def map(self, status_code: int, content: bytes) -> ListDataSourceSyncJobs2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_data_source_sync_jobs2_error_mapper: Final[
    ErrorMapper[ListDataSourceSyncJobs2ErrorBody]
] = _ListDataSourceSyncJobs2Error()
