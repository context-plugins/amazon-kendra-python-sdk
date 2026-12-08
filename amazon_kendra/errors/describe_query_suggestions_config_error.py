from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeQuerySuggestionsConfigErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeQuerySuggestionsConfigError:
    def map(self, status_code: int, content: bytes) -> DescribeQuerySuggestionsConfigErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_query_suggestions_config_error_mapper: Final[
    ErrorMapper[DescribeQuerySuggestionsConfigErrorBody]
] = _DescribeQuerySuggestionsConfigError()
