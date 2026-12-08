from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateAccessControlConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateAccessControlConfigurationError:
    def map(self, status_code: int, content: bytes) -> CreateAccessControlConfigurationErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_access_control_configuration_error_mapper: Final[
    ErrorMapper[CreateAccessControlConfigurationErrorBody]
] = _CreateAccessControlConfigurationError()
