from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experiences_summary import ExperiencesSummary, ExperiencesSummaryDict


class ListExperiencesResponse(SdkBaseModel):
    summary_items: Optional[list[ExperiencesSummary]] = Field(default=UNSET, alias="SummaryItems")
    """An array of summary information for one or more Amazon Kendra experiences."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, Amazon Kendra returns this token, which you can use in a later request to retrieve
    the next set of Amazon Kendra experiences."""


class ListExperiencesResponseDict(TypedDict):
    summary_items: NotRequired[list[ExperiencesSummaryDict]]
    next_token: NotRequired[str]
