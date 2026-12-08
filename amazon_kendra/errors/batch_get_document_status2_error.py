from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetDocumentStatus2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetDocumentStatus2Error:
    def map(self, status_code: int, content: bytes) -> BatchGetDocumentStatus2ErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_document_status2_error_mapper: Final[
    ErrorMapper[BatchGetDocumentStatus2ErrorBody]
] = _BatchGetDocumentStatus2Error()
