from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserContextPolicyDescribeIndexResponse(str, Enum):
    """The user context policy for the Amazon Kendra index."""

    ATTRIBUTE_FILTER = "ATTRIBUTE_FILTER"
    USER_TOKEN = "USER_TOKEN"

    __str__ = str.__str__


UserContextPolicyDescribeIndexResponseOrStr: TypeAlias = Annotated[
    UserContextPolicyDescribeIndexResponse | str, open_enum_validator(UserContextPolicyDescribeIndexResponse)
]
