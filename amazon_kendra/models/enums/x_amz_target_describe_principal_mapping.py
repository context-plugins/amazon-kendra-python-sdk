from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribePrincipalMapping(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_DESCRIBE_PRINCIPAL_MAPPING = "AWSKendraFrontendService.DescribePrincipalMapping"

    __str__ = str.__str__


XAmzTargetDescribePrincipalMappingOrStr: TypeAlias = Annotated[
    XAmzTargetDescribePrincipalMapping | str, open_enum_validator(XAmzTargetDescribePrincipalMapping)
]
