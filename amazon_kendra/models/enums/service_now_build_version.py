from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceNowBuildVersion(str, Enum):
    """The identifier of the release that the ServiceNow host is running. If the host is not running the LONDON release,
    use OTHERS."""

    LONDON = "LONDON"
    OTHERS = "OTHERS"

    __str__ = str.__str__


ServiceNowBuildVersionOrStr: TypeAlias = Annotated[
    ServiceNowBuildVersion | str, open_enum_validator(ServiceNowBuildVersion)
]
