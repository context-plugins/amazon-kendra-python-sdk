from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code_batch_put_document_response_failed_document import (
    ErrorCodeBatchPutDocumentResponseFailedDocumentOrStr,
)


class BatchPutDocumentResponseFailedDocument(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the document."""

    data_source_id: Optional[str] = Field(default=UNSET, alias="DataSourceId")
    """The identifier of the data source connector that the failed document belongs to."""

    error_code: Optional[ErrorCodeBatchPutDocumentResponseFailedDocumentOrStr] = Field(default=UNSET, alias="ErrorCode")
    """The type of error that caused the document to fail to be indexed."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """A description of the reason why the document could not be indexed."""


class BatchPutDocumentResponseFailedDocumentDict(TypedDict):
    id: NotRequired[str]
    data_source_id: NotRequired[str]
    error_code: NotRequired[ErrorCodeBatchPutDocumentResponseFailedDocumentOrStr]
    error_message: NotRequired[str]
