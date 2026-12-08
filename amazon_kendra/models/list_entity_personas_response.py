from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .personas_summary import PersonasSummary, PersonasSummaryDict


class ListEntityPersonasResponse(SdkBaseModel):
    summary_items: Optional[list[PersonasSummary]] = Field(default=UNSET, alias="SummaryItems")
    """An array of summary information for one or more users or groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, Amazon Kendra returns this token, which you can use in a later request to retrieve
    the next set of users or groups."""


class ListEntityPersonasResponseDict(TypedDict):
    summary_items: NotRequired[list[PersonasSummaryDict]]
    next_token: NotRequired[str]
