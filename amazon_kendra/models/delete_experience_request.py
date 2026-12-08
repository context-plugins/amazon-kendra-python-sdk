from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteExperienceRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of your Amazon Kendra experience you want to delete."""

    index_id: str = Field(alias="IndexId")
    """The identifier of the index for your Amazon Kendra experience."""


class DeleteExperienceRequestDict(TypedDict):
    id: str
    index_id: str
