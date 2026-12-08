from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListThesauri(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_LIST_THESAURI = "AWSKendraFrontendService.ListThesauri"

    __str__ = str.__str__


XAmzTargetListThesauriOrStr: TypeAlias = Annotated[
    XAmzTargetListThesauri | str, open_enum_validator(XAmzTargetListThesauri)
]
