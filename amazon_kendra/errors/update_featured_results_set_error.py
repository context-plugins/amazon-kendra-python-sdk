from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateFeaturedResultsSetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateFeaturedResultsSetError:
    def map(self, status_code: int, content: bytes) -> UpdateFeaturedResultsSetErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_featured_results_set_error_mapper: Final[
    ErrorMapper[UpdateFeaturedResultsSetErrorBody]
] = _UpdateFeaturedResultsSetError()
