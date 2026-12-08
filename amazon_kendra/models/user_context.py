from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_group import DataSourceGroup, DataSourceGroupDict


class UserContext(SdkBaseModel):
    token: Optional[str] = Field(default=UNSET, alias="Token")
    """The user context token for filtering search results for a user. It must be a JWT or a JSON token."""

    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The identifier of the user you want to filter search results based on their access to documents."""

    groups: Optional[list[str]] = Field(default=UNSET, alias="Groups")
    """The list of groups you want to filter search results based on the groups' access to documents."""

    data_source_groups: Optional[list[DataSourceGroup]] = Field(default=UNSET, alias="DataSourceGroups")
    """The list of data source groups you want to filter search results based on groups' access to documents in that
    data source."""


class UserContextDict(TypedDict):
    token: NotRequired[str]
    user_id: NotRequired[str]
    groups: NotRequired[list[str]]
    data_source_groups: NotRequired[list[DataSourceGroupDict]]
