from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteFaq(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DELETE_FAQ = "AWSKendraFrontendService.DeleteFaq"

    __str__ = str.__str__


XAmzTargetDeleteFaqOrStr: TypeAlias = Annotated[XAmzTargetDeleteFaq | str, open_enum_validator(XAmzTargetDeleteFaq)]
