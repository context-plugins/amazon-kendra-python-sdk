from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKendraFrontendServiceDocumentsApi(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_BATCH_DELETE_DOCUMENT = "AWSKendraFrontendService.BatchDeleteDocument"

    __str__ = str.__str__


XAmzTargetAwsKendraFrontendServiceDocumentsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKendraFrontendServiceDocumentsApi | str,
    open_enum_validator(XAmzTargetAwsKendraFrontendServiceDocumentsApi),
]
