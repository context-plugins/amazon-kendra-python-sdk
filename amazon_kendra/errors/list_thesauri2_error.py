from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListThesauri2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListThesauri2Error:
    def map(self, status_code: int, content: bytes) -> ListThesauri2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_thesauri2_error_mapper: Final[ErrorMapper[ListThesauri2ErrorBody]] = _ListThesauri2Error()
