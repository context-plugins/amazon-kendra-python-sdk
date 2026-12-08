from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociatePersonasFromEntitiesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociatePersonasFromEntitiesError:
    def map(self, status_code: int, content: bytes) -> DisassociatePersonasFromEntitiesErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_personas_from_entities_error_mapper: Final[
    ErrorMapper[DisassociatePersonasFromEntitiesErrorBody]
] = _DisassociatePersonasFromEntitiesError()
