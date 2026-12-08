from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateIndexResponse(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the index. Use this identifier when you query an index, set up a data source, or index a
    document."""


class CreateIndexResponseDict(TypedDict):
    id: NotRequired[str]
