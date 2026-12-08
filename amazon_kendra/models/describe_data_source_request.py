from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeDataSourceRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the data source connector."""

    index_id: str = Field(alias="IndexId")
    """The identifier of the index used with the data source connector."""


class DescribeDataSourceRequestDict(TypedDict):
    id: str
    index_id: str
