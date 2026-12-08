from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .thesaurus_summary import ThesaurusSummary, ThesaurusSummaryDict


class ListThesauriResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, Amazon Kendra returns this token that you can use in the subsequent request to
    retrieve the next set of thesauri."""

    thesaurus_summary_items: Optional[list[ThesaurusSummary]] = Field(default=UNSET, alias="ThesaurusSummaryItems")
    """An array of summary information for a thesaurus or multiple thesauri."""


class ListThesauriResponseDict(TypedDict):
    next_token: NotRequired[str]
    thesaurus_summary_items: NotRequired[list[ThesaurusSummaryDict]]
