from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SharePointVersion(str, Enum):
    """The version of Microsoft SharePoint that you use."""

    SHAREPOINT_2013 = "SHAREPOINT_2013"
    SHAREPOINT_2016 = "SHAREPOINT_2016"
    SHAREPOINT_ONLINE = "SHAREPOINT_ONLINE"
    SHAREPOINT_2019 = "SHAREPOINT_2019"

    __str__ = str.__str__


SharePointVersionOrStr: TypeAlias = Annotated[SharePointVersion | str, open_enum_validator(SharePointVersion)]
