from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListEntityPersonasErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListEntityPersonasError:
    def map(self, status_code: int, content: bytes) -> ListEntityPersonasErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_entity_personas_error_mapper: Final[ErrorMapper[ListEntityPersonasErrorBody]] = _ListEntityPersonasError()
