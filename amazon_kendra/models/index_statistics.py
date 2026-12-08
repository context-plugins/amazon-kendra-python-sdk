from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .faq_statistics import FaqStatistics, FaqStatisticsDict
from .text_document_statistics import TextDocumentStatistics, TextDocumentStatisticsDict


class IndexStatistics(SdkBaseModel):
    faq_statistics: FaqStatistics = Field(alias="FaqStatistics")
    text_document_statistics: TextDocumentStatistics = Field(alias="TextDocumentStatistics")


class IndexStatisticsDict(TypedDict):
    faq_statistics: FaqStatisticsDict
    text_document_statistics: TextDocumentStatisticsDict
