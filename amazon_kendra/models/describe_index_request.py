from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeIndexRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the index you want to get information on."""


class DescribeIndexRequestDict(TypedDict):
    id: str
