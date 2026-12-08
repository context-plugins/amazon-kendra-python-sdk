from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AclConfiguration(SdkBaseModel):
    allowed_groups_column_name: str = Field(alias="AllowedGroupsColumnName")
    """A list of groups, separated by semi-colons, that filters a query response based on user context. The document is
    only returned to users that are in one of the groups specified in the UserContext field of the Query API."""


class AclConfigurationDict(TypedDict):
    allowed_groups_column_name: str
