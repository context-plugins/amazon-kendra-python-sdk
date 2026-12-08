from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code_batch_get_document_status_response_error import ErrorCodeBatchGetDocumentStatusResponseErrorOrStr


class BatchGetDocumentStatusResponseError(SdkBaseModel):
    document_id: Optional[str] = Field(default=UNSET, alias="DocumentId")
    """The identifier of the document whose status could not be retrieved."""

    data_source_id: Optional[str] = Field(default=UNSET, alias="DataSourceId")
    """The identifier of the data source connector that the failed document belongs to."""

    error_code: Optional[ErrorCodeBatchGetDocumentStatusResponseErrorOrStr] = Field(default=UNSET, alias="ErrorCode")
    """Indicates the source of the error."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """States that the API could not get the status of a document. This could be because the request is not valid or
    there is a system error."""


class BatchGetDocumentStatusResponseErrorDict(TypedDict):
    document_id: NotRequired[str]
    data_source_id: NotRequired[str]
    error_code: NotRequired[ErrorCodeBatchGetDocumentStatusResponseErrorOrStr]
    error_message: NotRequired[str]
