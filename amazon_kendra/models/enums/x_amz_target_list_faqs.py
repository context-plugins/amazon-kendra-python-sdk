from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFaqs(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_LIST_FAQS = "AWSKendraFrontendService.ListFaqs"

    __str__ = str.__str__


XAmzTargetListFaqsOrStr: TypeAlias = Annotated[XAmzTargetListFaqs | str, open_enum_validator(XAmzTargetListFaqs)]
