from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateIndexErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateIndexError:
    def map(self, status_code: int, content: bytes) -> UpdateIndexErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_index_error_mapper: Final[ErrorMapper[UpdateIndexErrorBody]] = _UpdateIndexError()
