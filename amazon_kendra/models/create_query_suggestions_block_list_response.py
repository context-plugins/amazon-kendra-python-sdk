from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateQuerySuggestionsBlockListResponse(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the block list."""


class CreateQuerySuggestionsBlockListResponseDict(TypedDict):
    id: NotRequired[str]
