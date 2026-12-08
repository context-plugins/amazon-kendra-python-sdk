from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FaqStatistics(SdkBaseModel):
    indexed_question_answers_count: int = Field(alias="IndexedQuestionAnswersCount")
    """The total number of FAQ questions and answers for an index."""


class FaqStatisticsDict(TypedDict):
    indexed_question_answers_count: int
