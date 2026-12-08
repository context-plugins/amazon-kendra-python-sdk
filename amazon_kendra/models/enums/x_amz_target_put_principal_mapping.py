from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutPrincipalMapping(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_PUT_PRINCIPAL_MAPPING = "AWSKendraFrontendService.PutPrincipalMapping"

    __str__ = str.__str__


XAmzTargetPutPrincipalMappingOrStr: TypeAlias = Annotated[
    XAmzTargetPutPrincipalMapping | str, open_enum_validator(XAmzTargetPutPrincipalMapping)
]
