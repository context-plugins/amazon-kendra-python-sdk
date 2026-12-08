from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_put_document_response_failed_document import (
    BatchPutDocumentResponseFailedDocument,
    BatchPutDocumentResponseFailedDocumentDict,
)


class BatchPutDocumentResponse(SdkBaseModel):
    failed_documents: Optional[list[BatchPutDocumentResponseFailedDocument]] = Field(
        default=UNSET, alias="FailedDocuments"
    )
    """A list of documents that were not added to the index because the document failed a validation check. Each
    document contains an error message that indicates why the document couldn't be added to the index. If there was an
    error adding a document to an index the error is reported in your Amazon Web Services CloudWatch log. For more
    information, see Monitoring Amazon Kendra with Amazon CloudWatch logs."""


class BatchPutDocumentResponseDict(TypedDict):
    failed_documents: NotRequired[list[BatchPutDocumentResponseFailedDocumentDict]]
