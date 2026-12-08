from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchPutDocument(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_BATCH_PUT_DOCUMENT = "AWSKendraFrontendService.BatchPutDocument"

    __str__ = str.__str__


XAmzTargetBatchPutDocumentOrStr: TypeAlias = Annotated[
    XAmzTargetBatchPutDocument | str, open_enum_validator(XAmzTargetBatchPutDocument)
]
