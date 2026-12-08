from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartDataSourceSyncJob2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartDataSourceSyncJob2Error:
    def map(self, status_code: int, content: bytes) -> StartDataSourceSyncJob2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_data_source_sync_job2_error_mapper: Final[
    ErrorMapper[StartDataSourceSyncJob2ErrorBody]
] = _StartDataSourceSyncJob2Error()
