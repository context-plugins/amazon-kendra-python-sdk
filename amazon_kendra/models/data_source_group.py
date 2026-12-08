from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DataSourceGroup(SdkBaseModel):
    group_id: str = Field(alias="GroupId")
    """The identifier of the group you want to add to your list of groups. This is for filtering search results based on
    the groups' access to documents."""

    data_source_id: str = Field(alias="DataSourceId")
    """The identifier of the data source group you want to add to your list of data source groups. This is for filtering
    search results based on the groups' access to documents in that data source."""


class DataSourceGroupDict(TypedDict):
    group_id: str
    data_source_id: str
