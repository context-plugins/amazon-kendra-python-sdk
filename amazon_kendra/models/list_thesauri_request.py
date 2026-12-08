from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListThesauriRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index with one or more thesauri."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a
    pagination token in the response. You can use this pagination token to retrieve the next set of thesauri
    (ThesaurusSummaryItems)."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of thesauri to return."""


class ListThesauriRequestDict(TypedDict):
    index_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
