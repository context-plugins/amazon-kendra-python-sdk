from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeExperienceRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of your Amazon Kendra experience you want to get information on."""

    index_id: str = Field(alias="IndexId")
    """The identifier of the index for your Amazon Kendra experience."""


class DescribeExperienceRequestDict(TypedDict):
    id: str
    index_id: str
