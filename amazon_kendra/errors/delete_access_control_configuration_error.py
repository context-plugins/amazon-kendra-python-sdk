from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAccessControlConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAccessControlConfigurationError:
    def map(self, status_code: int, content: bytes) -> DeleteAccessControlConfigurationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_access_control_configuration_error_mapper: Final[
    ErrorMapper[DeleteAccessControlConfigurationErrorBody]
] = _DeleteAccessControlConfigurationError()
