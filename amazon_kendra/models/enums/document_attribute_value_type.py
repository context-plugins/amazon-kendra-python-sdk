from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DocumentAttributeValueType(str, Enum):
    """The data type of the facet value. This is the same as the type defined for the index field when it was
    created."""

    STRING_VALUE = "STRING_VALUE"
    STRING_LIST_VALUE = "STRING_LIST_VALUE"
    LONG_VALUE = "LONG_VALUE"
    DATE_VALUE = "DATE_VALUE"

    __str__ = str.__str__


DocumentAttributeValueTypeOrStr: TypeAlias = Annotated[
    DocumentAttributeValueType | str, open_enum_validator(DocumentAttributeValueType)
]
