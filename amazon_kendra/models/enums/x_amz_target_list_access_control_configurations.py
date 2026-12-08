from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAccessControlConfigurations(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_LIST_ACCESS_CONTROL_CONFIGURATIONS = "AWSKendraFrontendService.ListAccessControlConfigurations"

    __str__ = str.__str__


XAmzTargetListAccessControlConfigurationsOrStr: TypeAlias = Annotated[
    XAmzTargetListAccessControlConfigurations | str, open_enum_validator(XAmzTargetListAccessControlConfigurations)
]
