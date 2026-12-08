from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListRescoreExecutionPlansRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If the response is truncated, Amazon Kendra Intelligent Ranking returns a pagination token in the response. You
    can use this pagination token to retrieve the next set of rescore execution plans."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of rescore execution plans to return."""


class ListRescoreExecutionPlansRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
