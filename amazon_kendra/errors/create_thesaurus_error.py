from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateThesaurusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateThesaurusError:
    def map(self, status_code: int, content: bytes) -> CreateThesaurusErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_thesaurus_error_mapper: Final[ErrorMapper[CreateThesaurusErrorBody]] = _CreateThesaurusError()
