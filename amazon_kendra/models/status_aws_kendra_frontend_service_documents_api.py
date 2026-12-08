from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.document_status import DocumentStatusOrStr


class StatusAwsKendraFrontendServiceDocumentsApi(SdkBaseModel):
    document_id: Optional[str] = Field(default=UNSET, alias="DocumentId")
    """The identifier of the document."""

    document_status: Optional[DocumentStatusOrStr] = Field(default=UNSET, alias="DocumentStatus")
    """The current status of a document. If the document was submitted for deletion, the status is NOT_FOUND after the
    document is deleted."""

    failure_code: Optional[str] = Field(default=UNSET, alias="FailureCode")
    """Indicates the source of the error."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="FailureReason")
    """Provides detailed information about why the document couldn't be indexed. Use this information to correct the
    error before you resubmit the document for indexing."""


class StatusAwsKendraFrontendServiceDocumentsApiDict(TypedDict):
    document_id: NotRequired[str]
    document_status: NotRequired[DocumentStatusOrStr]
    failure_code: NotRequired[str]
    failure_reason: NotRequired[str]
