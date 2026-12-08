from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

Retrieve2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _Retrieve2Error:
    def map(self, status_code: int, content: bytes) -> Retrieve2ErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


retrieve2_error_mapper: Final[ErrorMapper[Retrieve2ErrorBody]] = _Retrieve2Error()
