from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteThesaurus(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DELETE_THESAURUS = "AWSKendraFrontendService.DeleteThesaurus"

    __str__ = str.__str__


XAmzTargetDeleteThesaurusOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteThesaurus | str, open_enum_validator(XAmzTargetDeleteThesaurus)
]
