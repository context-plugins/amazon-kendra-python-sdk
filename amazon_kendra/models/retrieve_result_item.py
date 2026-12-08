from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_attribute import DocumentAttribute, DocumentAttributeDict
from .score_attributes import ScoreAttributes, ScoreAttributesDict


class RetrieveResultItem(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the relevant passage result."""

    document_id: Optional[str] = Field(default=UNSET, alias="DocumentId")
    """The identifier of the document."""

    document_title: Optional[str] = Field(default=UNSET, alias="DocumentTitle")
    """The title of the document."""

    content: Optional[str] = Field(default=UNSET, alias="Content")
    """The contents of the relevant passage."""

    document_uri: Optional[str] = Field(default=UNSET, alias="DocumentURI")
    """The URI of the original location of the document."""

    document_attributes: Optional[list[DocumentAttribute]] = Field(default=UNSET, alias="DocumentAttributes")
    """An array of document fields/attributes assigned to a document in the search results. For example, the document
    author (_author) or the source URI (_source_uri) of the document."""

    score_attributes: Optional[ScoreAttributes] = Field(default=UNSET, alias="ScoreAttributes")


class RetrieveResultItemDict(TypedDict):
    id: NotRequired[str]
    document_id: NotRequired[str]
    document_title: NotRequired[str]
    content: NotRequired[str]
    document_uri: NotRequired[str]
    document_attributes: NotRequired[list[DocumentAttributeDict]]
    score_attributes: NotRequired[ScoreAttributesDict]
