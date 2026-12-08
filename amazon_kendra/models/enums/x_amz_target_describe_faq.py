from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFaq(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_FAQ = "AWSKendraFrontendService.DescribeFaq"

    __str__ = str.__str__


XAmzTargetDescribeFaqOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFaq | str, open_enum_validator(XAmzTargetDescribeFaq)
]
