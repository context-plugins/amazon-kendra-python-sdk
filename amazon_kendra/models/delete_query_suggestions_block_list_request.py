from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteQuerySuggestionsBlockListRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index for the block list."""

    id: str = Field(alias="Id")
    """The identifier of the block list you want to delete."""


class DeleteQuerySuggestionsBlockListRequestDict(TypedDict):
    index_id: str
    id: str
