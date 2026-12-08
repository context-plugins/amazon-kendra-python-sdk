from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSubmitFeedback(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_SUBMIT_FEEDBACK = "AWSKendraFrontendService.SubmitFeedback"

    __str__ = str.__str__


XAmzTargetSubmitFeedbackOrStr: TypeAlias = Annotated[
    XAmzTargetSubmitFeedback | str, open_enum_validator(XAmzTargetSubmitFeedback)
]
