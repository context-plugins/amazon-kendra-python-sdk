from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsKendraFrontendServiceIndexesApi(str, Enum):
    """The data type of the index field."""

    STRING_VALUE = "STRING_VALUE"
    STRING_LIST_VALUE = "STRING_LIST_VALUE"
    LONG_VALUE = "LONG_VALUE"
    DATE_VALUE = "DATE_VALUE"

    __str__ = str.__str__


TypeAwsKendraFrontendServiceIndexesApiOrStr: TypeAlias = Annotated[
    TypeAwsKendraFrontendServiceIndexesApi | str, open_enum_validator(TypeAwsKendraFrontendServiceIndexesApi)
]
