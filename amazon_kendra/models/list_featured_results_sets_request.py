from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListFeaturedResultsSetsRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index used for featuring results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, Amazon Kendra returns a pagination token in the response. You can use this
    pagination token to retrieve the next set of featured results sets."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of featured results sets to return."""


class ListFeaturedResultsSetsRequestDict(TypedDict):
    index_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
