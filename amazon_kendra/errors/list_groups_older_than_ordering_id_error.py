from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListGroupsOlderThanOrderingIdErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListGroupsOlderThanOrderingIdError:
    def map(self, status_code: int, content: bytes) -> ListGroupsOlderThanOrderingIdErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_groups_older_than_ordering_id_error_mapper: Final[
    ErrorMapper[ListGroupsOlderThanOrderingIdErrorBody]
] = _ListGroupsOlderThanOrderingIdError()
