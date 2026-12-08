from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListFeaturedResultsSetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListFeaturedResultsSetsError:
    def map(self, status_code: int, content: bytes) -> ListFeaturedResultsSetsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_featured_results_sets_error_mapper: Final[
    ErrorMapper[ListFeaturedResultsSetsErrorBody]
] = _ListFeaturedResultsSetsError()
