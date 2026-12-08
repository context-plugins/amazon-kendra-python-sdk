from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeThesaurus(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_THESAURUS = "AWSKendraFrontendService.DescribeThesaurus"

    __str__ = str.__str__


XAmzTargetDescribeThesaurusOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeThesaurus | str, open_enum_validator(XAmzTargetDescribeThesaurus)
]
