from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code_aws_kendra_frontend_service_documents_api import (
    ErrorCodeAwsKendraFrontendServiceDocumentsApiOrStr,
)


class BatchDeleteDocumentResponseFailedDocument(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the document that couldn't be removed from the index."""

    data_source_id: Optional[str] = Field(default=UNSET, alias="DataSourceId")
    """The identifier of the data source connector that the document belongs to."""

    error_code: Optional[ErrorCodeAwsKendraFrontendServiceDocumentsApiOrStr] = Field(default=UNSET, alias="ErrorCode")
    """The error code for why the document couldn't be removed from the index."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """An explanation for why the document couldn't be removed from the index."""


class BatchDeleteDocumentResponseFailedDocumentDict(TypedDict):
    id: NotRequired[str]
    data_source_id: NotRequired[str]
    error_code: NotRequired[ErrorCodeAwsKendraFrontendServiceDocumentsApiOrStr]
    error_message: NotRequired[str]
