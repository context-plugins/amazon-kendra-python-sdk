from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_get_document_status_response_error import (
    BatchGetDocumentStatusResponseError,
    BatchGetDocumentStatusResponseErrorDict,
)
from .status_aws_kendra_frontend_service_documents_api import (
    StatusAwsKendraFrontendServiceDocumentsApi,
    StatusAwsKendraFrontendServiceDocumentsApiDict,
)


class BatchGetDocumentStatusResponse(SdkBaseModel):
    errors: Optional[list[BatchGetDocumentStatusResponseError]] = Field(default=UNSET, alias="Errors")
    """A list of documents that Amazon Kendra couldn't get the status for. The list includes the ID of the document and
    the reason that the status couldn't be found."""

    document_status_list: Optional[list[StatusAwsKendraFrontendServiceDocumentsApi]] = Field(
        default=UNSET, alias="DocumentStatusList"
    )
    """The status of documents. The status indicates if the document is waiting to be indexed, is in the process of
    indexing, has completed indexing, or failed indexing. If a document failed indexing, the status provides the reason
    why."""


class BatchGetDocumentStatusResponseDict(TypedDict):
    errors: NotRequired[list[BatchGetDocumentStatusResponseErrorDict]]
    document_status_list: NotRequired[list[StatusAwsKendraFrontendServiceDocumentsApiDict]]
