from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeExperience(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_EXPERIENCE = "AWSKendraFrontendService.DescribeExperience"

    __str__ = str.__str__


XAmzTargetDescribeExperienceOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeExperience | str, open_enum_validator(XAmzTargetDescribeExperience)
]
