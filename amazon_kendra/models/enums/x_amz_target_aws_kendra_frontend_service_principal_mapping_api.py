from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsKendraFrontendServicePrincipalMappingApi(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DELETE_PRINCIPAL_MAPPING = "AWSKendraFrontendService.DeletePrincipalMapping"

    __str__ = str.__str__


XAmzTargetAwsKendraFrontendServicePrincipalMappingApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsKendraFrontendServicePrincipalMappingApi | str,
    open_enum_validator(XAmzTargetAwsKendraFrontendServicePrincipalMappingApi),
]
