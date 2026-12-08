from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_delete_document_response_failed_document import (
    BatchDeleteDocumentResponseFailedDocument,
    BatchDeleteDocumentResponseFailedDocumentDict,
)


class BatchDeleteDocumentResponse(SdkBaseModel):
    failed_documents: Optional[list[BatchDeleteDocumentResponseFailedDocument]] = Field(
        default=UNSET, alias="FailedDocuments"
    )
    """A list of documents that could not be removed from the index. Each entry contains an error message that indicates
    why the document couldn't be removed from the index."""


class BatchDeleteDocumentResponseDict(TypedDict):
    failed_documents: NotRequired[list[BatchDeleteDocumentResponseFailedDocumentDict]]
