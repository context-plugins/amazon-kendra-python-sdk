from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKendraFrontendServiceThesaurusApi(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_CREATE_THESAURUS = "AWSKendraFrontendService.CreateThesaurus"

    __str__ = str.__str__


XAmzTargetAwsKendraFrontendServiceThesaurusApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKendraFrontendServiceThesaurusApi | str,
    open_enum_validator(XAmzTargetAwsKendraFrontendServiceThesaurusApi),
]
