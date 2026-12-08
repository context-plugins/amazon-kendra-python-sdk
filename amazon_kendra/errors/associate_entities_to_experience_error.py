from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssociateEntitiesToExperienceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssociateEntitiesToExperienceError:
    def map(self, status_code: int, content: bytes) -> AssociateEntitiesToExperienceErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


associate_entities_to_experience_error_mapper: Final[
    ErrorMapper[AssociateEntitiesToExperienceErrorBody]
] = _AssociateEntitiesToExperienceError()
