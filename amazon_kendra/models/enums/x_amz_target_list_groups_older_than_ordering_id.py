from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListGroupsOlderThanOrderingId(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_LIST_GROUPS_OLDER_THAN_ORDERING_ID = "AWSKendraFrontendService.ListGroupsOlderThanOrderingId"

    __str__ = str.__str__


XAmzTargetListGroupsOlderThanOrderingIdOrStr: TypeAlias = Annotated[
    XAmzTargetListGroupsOlderThanOrderingId | str, open_enum_validator(XAmzTargetListGroupsOlderThanOrderingId)
]
