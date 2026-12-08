from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateThesaurus(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_UPDATE_THESAURUS = "AWSKendraFrontendService.UpdateThesaurus"

    __str__ = str.__str__


XAmzTargetUpdateThesaurusOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateThesaurus | str, open_enum_validator(XAmzTargetUpdateThesaurus)
]
