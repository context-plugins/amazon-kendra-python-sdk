from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGitHubConfiguration(str, Enum):
    """The type of GitHub service you want to connect to—GitHub Enterprise Cloud (SaaS) or GitHub Enterprise Server (on
    premises)."""

    SAAS = "SAAS"
    ON_PREMISE = "ON_PREMISE"

    __str__ = str.__str__


TypeGitHubConfigurationOrStr: TypeAlias = Annotated[
    TypeGitHubConfiguration | str, open_enum_validator(TypeGitHubConfiguration)
]
