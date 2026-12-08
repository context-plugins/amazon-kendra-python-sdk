from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRetrieve(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_RETRIEVE = "AWSKendraFrontendService.Retrieve"

    __str__ = str.__str__


XAmzTargetRetrieveOrStr: TypeAlias = Annotated[XAmzTargetRetrieve | str, open_enum_validator(XAmzTargetRetrieve)]
