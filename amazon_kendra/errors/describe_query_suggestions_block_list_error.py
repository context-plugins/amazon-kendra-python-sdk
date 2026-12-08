from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeQuerySuggestionsBlockListErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeQuerySuggestionsBlockListError:
    def map(self, status_code: int, content: bytes) -> DescribeQuerySuggestionsBlockListErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_query_suggestions_block_list_error_mapper: Final[
    ErrorMapper[DescribeQuerySuggestionsBlockListErrorBody]
] = _DescribeQuerySuggestionsBlockListError()
