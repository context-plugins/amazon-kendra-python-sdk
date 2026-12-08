from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserContextPolicy(str, Enum):
    """The user context policy. If you're using an Amazon Kendra Gen AI Enterprise Edition index, you can only use
    ATTRIBUTE_FILTER to filter search results by user context. If you're using an Amazon Kendra Gen AI Enterprise
    Edition index and you try to use USER_TOKEN to configure user context policy, Amazon Kendra returns a
    ValidationException error. ATTRIBUTE_FILTER All indexed content is searchable and displayable for all users. If you
    want to filter search results on user context, you can use the attribute filters of _user_id and _group_ids or you
    can provide user and group information in UserCon"""

    ATTRIBUTE_FILTER = "ATTRIBUTE_FILTER"
    USER_TOKEN = "USER_TOKEN"

    __str__ = str.__str__


UserContextPolicyOrStr: TypeAlias = Annotated[UserContextPolicy | str, open_enum_validator(UserContextPolicy)]
