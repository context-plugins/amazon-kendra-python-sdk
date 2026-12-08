from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetQuery(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_QUERY = "AWSKendraFrontendService.Query"

    __str__ = str.__str__


XAmzTargetQueryOrStr: TypeAlias = Annotated[XAmzTargetQuery | str, open_enum_validator(XAmzTargetQuery)]
