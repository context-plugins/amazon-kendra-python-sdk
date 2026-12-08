from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TextDocumentStatistics(SdkBaseModel):
    indexed_text_documents_count: int = Field(alias="IndexedTextDocumentsCount")
    """The number of text documents indexed."""

    indexed_text_bytes: int = Field(alias="IndexedTextBytes")
    """The total size, in bytes, of the indexed documents."""


class TextDocumentStatisticsDict(TypedDict):
    indexed_text_documents_count: int
    indexed_text_bytes: int
