from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsKendraFrontendServiceOperationsApi(str, Enum):
    """The highlight type."""

    STANDARD = "STANDARD"
    THESAURUS_SYNONYM = "THESAURUS_SYNONYM"

    __str__ = str.__str__


TypeAwsKendraFrontendServiceOperationsApiOrStr: TypeAlias = Annotated[
    TypeAwsKendraFrontendServiceOperationsApi | str, open_enum_validator(TypeAwsKendraFrontendServiceOperationsApi)
]
