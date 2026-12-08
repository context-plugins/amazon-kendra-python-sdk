from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DocumentStatus(str, Enum):
    """The current status of a document. If the document was submitted for deletion, the status is NOT_FOUND after the
    document is deleted."""

    NOT_FOUND = "NOT_FOUND"
    PROCESSING = "PROCESSING"
    INDEXED = "INDEXED"
    UPDATED = "UPDATED"
    FAILED = "FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"

    __str__ = str.__str__


DocumentStatusOrStr: TypeAlias = Annotated[DocumentStatus | str, open_enum_validator(DocumentStatus)]
