from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_attribute import DocumentAttribute, DocumentAttributeDict


class SourceDocument(SdkBaseModel):
    document_id: Optional[str] = Field(default=UNSET, alias="DocumentId")
    """The identifier of the document used for a query suggestion."""

    suggestion_attributes: Optional[list[str]] = Field(default=UNSET, alias="SuggestionAttributes")
    """The document fields/attributes used for a query suggestion."""

    additional_attributes: Optional[list[DocumentAttribute]] = Field(default=UNSET, alias="AdditionalAttributes")
    """The additional fields/attributes to include in the response. You can use additional fields to provide extra
    information in the response. Additional fields are not used to based suggestions on."""


class SourceDocumentDict(TypedDict):
    document_id: NotRequired[str]
    suggestion_attributes: NotRequired[list[str]]
    additional_attributes: NotRequired[list[DocumentAttributeDict]]
