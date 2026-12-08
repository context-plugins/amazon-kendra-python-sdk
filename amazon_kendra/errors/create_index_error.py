from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateIndexErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateIndexError:
    def map(self, status_code: int, content: bytes) -> CreateIndexErrorBody:
        match status_code:
            case 400 | 402 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_index_error_mapper: Final[ErrorMapper[CreateIndexErrorBody]] = _CreateIndexError()
