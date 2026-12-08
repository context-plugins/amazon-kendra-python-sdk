from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserContextPolicyUpdateIndexRequest(str, Enum):
    """The user context policy. If you're using an Amazon Kendra Gen AI Enterprise Edition index, you can only use
    ATTRIBUTE_FILTER to filter search results by user context. If you're using an Amazon Kendra Gen AI Enterprise
    Edition index and you try to use USER_TOKEN to configure user context policy, Amazon Kendra returns a
    ValidationException error."""

    ATTRIBUTE_FILTER = "ATTRIBUTE_FILTER"
    USER_TOKEN = "USER_TOKEN"

    __str__ = str.__str__


UserContextPolicyUpdateIndexRequestOrStr: TypeAlias = Annotated[
    UserContextPolicyUpdateIndexRequest | str, open_enum_validator(UserContextPolicyUpdateIndexRequest)
]
