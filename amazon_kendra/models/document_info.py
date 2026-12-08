from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_attribute import DocumentAttribute, DocumentAttributeDict


class DocumentInfo(SdkBaseModel):
    document_id: str = Field(alias="DocumentId")
    """The identifier of the document."""

    attributes: Optional[list[DocumentAttribute]] = Field(default=UNSET, alias="Attributes")
    """Attributes that identify a specific version of a document to check. The only valid attributes are: version
    datasourceId jobExecutionId The attributes follow these rules: dataSourceId and jobExecutionId must be used
    together. version is ignored if dataSourceId and jobExecutionId are not provided. If dataSourceId and jobExecutionId
    are provided, but version is not, the version defaults to "0"."""


class DocumentInfoDict(TypedDict):
    document_id: str
    attributes: NotRequired[list[DocumentAttributeDict]]
