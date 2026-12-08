from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ClearQuerySuggestionsRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index you want to clear query suggestions from."""


class ClearQuerySuggestionsRequestDict(TypedDict):
    index_id: str
