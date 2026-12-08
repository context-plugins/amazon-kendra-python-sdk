from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteIndexErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteIndexError:
    def map(self, status_code: int, content: bytes) -> DeleteIndexErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_index_error_mapper: Final[ErrorMapper[DeleteIndexErrorBody]] = _DeleteIndexError()
