from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteAccessControlConfiguration(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DELETE_ACCESS_CONTROL_CONFIGURATION = "AWSKendraFrontendService.DeleteAccessControlConfiguration"

    __str__ = str.__str__


XAmzTargetDeleteAccessControlConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteAccessControlConfiguration | str, open_enum_validator(XAmzTargetDeleteAccessControlConfiguration)
]
