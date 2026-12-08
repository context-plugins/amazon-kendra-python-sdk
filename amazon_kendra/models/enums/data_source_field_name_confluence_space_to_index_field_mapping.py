from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataSourceFieldNameConfluenceSpaceToIndexFieldMapping(str, Enum):
    """The name of the field in the data source."""

    DISPLAY_URL = "DISPLAY_URL"
    ITEM_TYPE = "ITEM_TYPE"
    SPACE_KEY = "SPACE_KEY"
    URL = "URL"

    __str__ = str.__str__


DataSourceFieldNameConfluenceSpaceToIndexFieldMappingOrStr: TypeAlias = Annotated[
    DataSourceFieldNameConfluenceSpaceToIndexFieldMapping | str,
    open_enum_validator(DataSourceFieldNameConfluenceSpaceToIndexFieldMapping),
]
