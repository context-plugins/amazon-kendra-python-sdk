from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateFaqErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateFaqError:
    def map(self, status_code: int, content: bytes) -> CreateFaqErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_faq_error_mapper: Final[ErrorMapper[CreateFaqErrorBody]] = _CreateFaqError()
