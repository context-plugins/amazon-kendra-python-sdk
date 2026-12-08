from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeQuerySuggestionsConfigRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index with query suggestions that you want to get information on."""


class DescribeQuerySuggestionsConfigRequestDict(TypedDict):
    index_id: str
