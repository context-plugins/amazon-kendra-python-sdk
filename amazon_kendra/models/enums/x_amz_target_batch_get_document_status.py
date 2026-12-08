from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchGetDocumentStatus(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_BATCH_GET_DOCUMENT_STATUS = "AWSKendraFrontendService.BatchGetDocumentStatus"

    __str__ = str.__str__


XAmzTargetBatchGetDocumentStatusOrStr: TypeAlias = Annotated[
    XAmzTargetBatchGetDocumentStatus | str, open_enum_validator(XAmzTargetBatchGetDocumentStatus)
]
