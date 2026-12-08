from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateFeaturedResultsSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateFeaturedResultsSetError:
    def map(self, status_code: int, content: bytes) -> CreateFeaturedResultsSetErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_featured_results_set_error_mapper: Final[
    ErrorMapper[CreateFeaturedResultsSetErrorBody]
] = _CreateFeaturedResultsSetError()
