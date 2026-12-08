from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteIndexRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the index you want to delete."""


class DeleteIndexRequestDict(TypedDict):
    id: str
