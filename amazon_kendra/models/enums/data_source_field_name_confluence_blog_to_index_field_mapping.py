from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataSourceFieldNameConfluenceBlogToIndexFieldMapping(str, Enum):
    """The name of the field in the data source."""

    AUTHOR = "AUTHOR"
    DISPLAY_URL = "DISPLAY_URL"
    ITEM_TYPE = "ITEM_TYPE"
    LABELS = "LABELS"
    PUBLISH_DATE = "PUBLISH_DATE"
    SPACE_KEY = "SPACE_KEY"
    SPACE_NAME = "SPACE_NAME"
    URL = "URL"
    VERSION = "VERSION"

    __str__ = str.__str__


DataSourceFieldNameConfluenceBlogToIndexFieldMappingOrStr: TypeAlias = Annotated[
    DataSourceFieldNameConfluenceBlogToIndexFieldMapping | str,
    open_enum_validator(DataSourceFieldNameConfluenceBlogToIndexFieldMapping),
]
