from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateQuerySuggestionsBlockListErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateQuerySuggestionsBlockListError:
    def map(self, status_code: int, content: bytes) -> CreateQuerySuggestionsBlockListErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_query_suggestions_block_list_error_mapper: Final[
    ErrorMapper[CreateQuerySuggestionsBlockListErrorBody]
] = _CreateQuerySuggestionsBlockListError()
