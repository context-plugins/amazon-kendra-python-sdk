from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociateEntitiesFromExperienceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociateEntitiesFromExperienceError:
    def map(self, status_code: int, content: bytes) -> DisassociateEntitiesFromExperienceErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_entities_from_experience_error_mapper: Final[
    ErrorMapper[DisassociateEntitiesFromExperienceErrorBody]
] = _DisassociateEntitiesFromExperienceError()
