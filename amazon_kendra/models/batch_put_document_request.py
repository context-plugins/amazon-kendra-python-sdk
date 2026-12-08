from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_document_enrichment_configuration import (
    CustomDocumentEnrichmentConfiguration,
    CustomDocumentEnrichmentConfigurationDict,
)
from .document import Document, DocumentDict


class BatchPutDocumentRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index to add the documents to. You need to create the index first using the CreateIndex
    API."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of an IAM role with permission to access your S3 bucket. For more information, see
    IAM access roles for Amazon Kendra."""

    documents: list[Document] = Field(alias="Documents")
    """One or more documents to add to the index. Documents have the following file size limits. 50 MB total size for
    any file 5 MB extracted text for any file For more information, see Quotas."""

    custom_document_enrichment_configuration: Optional[CustomDocumentEnrichmentConfiguration] = Field(
        default=UNSET, alias="CustomDocumentEnrichmentConfiguration"
    )


class BatchPutDocumentRequestDict(TypedDict):
    index_id: str
    role_arn: NotRequired[str]
    documents: list[DocumentDict]
    custom_document_enrichment_configuration: NotRequired[CustomDocumentEnrichmentConfigurationDict]
