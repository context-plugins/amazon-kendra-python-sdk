from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetSnapshots(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_GET_SNAPSHOTS = "AWSKendraFrontendService.GetSnapshots"

    __str__ = str.__str__


XAmzTargetGetSnapshotsOrStr: TypeAlias = Annotated[
    XAmzTargetGetSnapshots | str, open_enum_validator(XAmzTargetGetSnapshots)
]
