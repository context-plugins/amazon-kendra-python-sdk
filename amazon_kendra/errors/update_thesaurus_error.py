from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateThesaurusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateThesaurusError:
    def map(self, status_code: int, content: bytes) -> UpdateThesaurusErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_thesaurus_error_mapper: Final[ErrorMapper[UpdateThesaurusErrorBody]] = _UpdateThesaurusError()
