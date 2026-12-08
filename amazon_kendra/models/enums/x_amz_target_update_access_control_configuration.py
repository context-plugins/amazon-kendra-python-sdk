from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateAccessControlConfiguration(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_UPDATE_ACCESS_CONTROL_CONFIGURATION = "AWSKendraFrontendService.UpdateAccessControlConfiguration"

    __str__ = str.__str__


XAmzTargetUpdateAccessControlConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateAccessControlConfiguration | str, open_enum_validator(XAmzTargetUpdateAccessControlConfiguration)
]
