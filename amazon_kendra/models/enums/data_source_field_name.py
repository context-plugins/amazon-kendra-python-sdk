from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataSourceFieldName(str, Enum):
    """The name of the field in the data source. You must first create the index field using the UpdateIndex API."""

    AUTHOR = "AUTHOR"
    CONTENT_TYPE = "CONTENT_TYPE"
    CREATED_DATE = "CREATED_DATE"
    DISPLAY_URL = "DISPLAY_URL"
    FILE_SIZE = "FILE_SIZE"
    ITEM_TYPE = "ITEM_TYPE"
    PARENT_ID = "PARENT_ID"
    SPACE_KEY = "SPACE_KEY"
    SPACE_NAME = "SPACE_NAME"
    URL = "URL"
    VERSION = "VERSION"

    __str__ = str.__str__


DataSourceFieldNameOrStr: TypeAlias = Annotated[DataSourceFieldName | str, open_enum_validator(DataSourceFieldName)]
