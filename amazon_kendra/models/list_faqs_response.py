from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .faq_summary import FaqSummary, FaqSummaryDict


class ListFaqsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to
    retrieve the next set of FAQs."""

    faq_summary_items: Optional[list[FaqSummary]] = Field(default=UNSET, alias="FaqSummaryItems")
    """Summary information about the FAQs for a specified index."""


class ListFaqsResponseDict(TypedDict):
    next_token: NotRequired[str]
    faq_summary_items: NotRequired[list[FaqSummaryDict]]
