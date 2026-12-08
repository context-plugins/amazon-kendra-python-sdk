from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRescore(str, Enum):
    AWS_KENDRA_RERANKING_FRONTEND_SERVICE_RESCORE = "AWSKendraRerankingFrontendService.Rescore"

    __str__ = str.__str__


XAmzTargetRescoreOrStr: TypeAlias = Annotated[XAmzTargetRescore | str, open_enum_validator(XAmzTargetRescore)]
