from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .featured_results_set_summary import FeaturedResultsSetSummary, FeaturedResultsSetSummaryDict


class ListFeaturedResultsSetsResponse(SdkBaseModel):
    featured_results_set_summary_items: Optional[list[FeaturedResultsSetSummary]] = Field(
        default=UNSET, alias="FeaturedResultsSetSummaryItems"
    )
    """An array of summary information for one or more featured results sets."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, Amazon Kendra returns a pagination token in the response."""


class ListFeaturedResultsSetsResponseDict(TypedDict):
    featured_results_set_summary_items: NotRequired[list[FeaturedResultsSetSummaryDict]]
    next_token: NotRequired[str]
