from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .document_info import DocumentInfo, DocumentInfoDict


class BatchGetDocumentStatusRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index to add documents to. The index ID is returned by the CreateIndex API."""

    document_info_list: list[DocumentInfo] = Field(alias="DocumentInfoList")
    """A list of DocumentInfo objects that identify the documents for which to get the status. You identify the
    documents by their document ID and optional attributes."""


class BatchGetDocumentStatusRequestDict(TypedDict):
    index_id: str
    document_info_list: list[DocumentInfoDict]
