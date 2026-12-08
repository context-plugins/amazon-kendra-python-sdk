from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDataSourceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDataSourceError:
    def map(self, status_code: int, content: bytes) -> DeleteDataSourceErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_data_source_error_mapper: Final[ErrorMapper[DeleteDataSourceErrorBody]] = _DeleteDataSourceError()
