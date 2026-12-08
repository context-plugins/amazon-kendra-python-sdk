from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .click_feedback import ClickFeedback, ClickFeedbackDict
from .relevance_feedback import RelevanceFeedback, RelevanceFeedbackDict


class SubmitFeedbackRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index that was queried."""

    query_id: str = Field(alias="QueryId")
    """The identifier of the specific query for which you are submitting feedback. The query ID is returned in the
    response to the Query API."""

    click_feedback_items: Optional[list[ClickFeedback]] = Field(default=UNSET, alias="ClickFeedbackItems")
    """Tells Amazon Kendra that a particular search result link was chosen by the user."""

    relevance_feedback_items: Optional[list[RelevanceFeedback]] = Field(default=UNSET, alias="RelevanceFeedbackItems")
    """Provides Amazon Kendra with relevant or not relevant feedback for whether a particular item was relevant to the
    search."""


class SubmitFeedbackRequestDict(TypedDict):
    index_id: str
    query_id: str
    click_feedback_items: NotRequired[list[ClickFeedbackDict]]
    relevance_feedback_items: NotRequired[list[RelevanceFeedbackDict]]
