from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source_document import SourceDocument, SourceDocumentDict
from .suggestion_value import SuggestionValue, SuggestionValueDict


class Suggestion(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The UUID (universally unique identifier) of a single query suggestion."""

    value: Optional[SuggestionValue] = Field(default=UNSET, alias="Value")
    source_documents: Optional[list[SourceDocument]] = Field(default=UNSET, alias="SourceDocuments")
    """The list of document IDs and their fields/attributes that are used for a single query suggestion, if document
    fields set to use for query suggestions."""


class SuggestionDict(TypedDict):
    id: NotRequired[str]
    value: NotRequired[SuggestionValueDict]
    source_documents: NotRequired[list[SourceDocumentDict]]
