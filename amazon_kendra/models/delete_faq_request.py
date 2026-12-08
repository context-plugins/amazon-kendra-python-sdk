from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteFaqRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the FAQ you want to remove."""

    index_id: str = Field(alias="IndexId")
    """The identifier of the index for the FAQ."""


class DeleteFaqRequestDict(TypedDict):
    id: str
    index_id: str
