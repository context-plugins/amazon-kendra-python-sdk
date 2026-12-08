from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateExperienceResponse(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of your Amazon Kendra experience."""


class CreateExperienceResponseDict(TypedDict):
    id: str
