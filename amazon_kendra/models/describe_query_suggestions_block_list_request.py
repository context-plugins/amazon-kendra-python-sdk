from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeQuerySuggestionsBlockListRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index for the block list."""

    id: str = Field(alias="Id")
    """The identifier of the block list you want to get information on."""


class DescribeQuerySuggestionsBlockListRequestDict(TypedDict):
    index_id: str
    id: str
