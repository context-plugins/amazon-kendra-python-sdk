from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDataSources(str, Enum):
    AWS_KENDRA_FRONTEND_SERVICE_LIST_DATA_SOURCES = "AWSKendraFrontendService.ListDataSources"

    __str__ = str.__str__


XAmzTargetListDataSourcesOrStr: TypeAlias = Annotated[
    XAmzTargetListDataSources | str, open_enum_validator(XAmzTargetListDataSources)
]
