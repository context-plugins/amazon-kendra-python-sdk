from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rescore_execution_plan_summary import RescoreExecutionPlanSummary, RescoreExecutionPlanSummaryDict


class ListRescoreExecutionPlansResponse(SdkBaseModel):
    summary_items: Optional[list[RescoreExecutionPlanSummary]] = Field(default=UNSET, alias="SummaryItems")
    """An array of summary information for one or more rescore execution plans."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, Amazon Kendra Intelligent Ranking returns a pagination token in the response."""


class ListRescoreExecutionPlansResponseDict(TypedDict):
    summary_items: NotRequired[list[RescoreExecutionPlanSummaryDict]]
    next_token: NotRequired[str]
