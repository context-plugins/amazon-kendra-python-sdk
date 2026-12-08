from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateDataSourceResponse(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the data source connector."""


class CreateDataSourceResponseDict(TypedDict):
    id: str
