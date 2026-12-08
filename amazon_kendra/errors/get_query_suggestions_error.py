from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetQuerySuggestionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetQuerySuggestionsError:
    def map(self, status_code: int, content: bytes) -> GetQuerySuggestionsErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_query_suggestions_error_mapper: Final[ErrorMapper[GetQuerySuggestionsErrorBody]] = _GetQuerySuggestionsError()
