from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_attribute import DocumentAttribute, DocumentAttributeDict
from .text_with_highlights import TextWithHighlights, TextWithHighlightsDict


class ExpandedResultItem(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier for the expanded result."""

    document_id: Optional[str] = Field(default=UNSET, alias="DocumentId")
    """The idenitifier of the document."""

    document_title: Optional[TextWithHighlights] = Field(default=UNSET, alias="DocumentTitle")
    document_excerpt: Optional[TextWithHighlights] = Field(default=UNSET, alias="DocumentExcerpt")
    document_uri: Optional[str] = Field(default=UNSET, alias="DocumentURI")
    """The URI of the original location of the document."""

    document_attributes: Optional[list[DocumentAttribute]] = Field(default=UNSET, alias="DocumentAttributes")
    """An array of document attributes assigned to a document in the search results. For example, the document author
    ("_author") or the source URI ("_source_uri") of the document."""


class ExpandedResultItemDict(TypedDict):
    id: NotRequired[str]
    document_id: NotRequired[str]
    document_title: NotRequired[TextWithHighlightsDict]
    document_excerpt: NotRequired[TextWithHighlightsDict]
    document_uri: NotRequired[str]
    document_attributes: NotRequired[list[DocumentAttributeDict]]
