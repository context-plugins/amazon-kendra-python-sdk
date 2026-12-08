from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataSourceFieldNameConfluencePageToIndexFieldMapping(str, Enum):
    """The name of the field in the data source."""

    AUTHOR = "AUTHOR"
    CONTENT_STATUS = "CONTENT_STATUS"
    CREATED_DATE = "CREATED_DATE"
    DISPLAY_URL = "DISPLAY_URL"
    ITEM_TYPE = "ITEM_TYPE"
    LABELS = "LABELS"
    MODIFIED_DATE = "MODIFIED_DATE"
    PARENT_ID = "PARENT_ID"
    SPACE_KEY = "SPACE_KEY"
    SPACE_NAME = "SPACE_NAME"
    URL = "URL"
    VERSION = "VERSION"

    __str__ = str.__str__


DataSourceFieldNameConfluencePageToIndexFieldMappingOrStr: TypeAlias = Annotated[
    DataSourceFieldNameConfluencePageToIndexFieldMapping | str,
    open_enum_validator(DataSourceFieldNameConfluencePageToIndexFieldMapping),
]
