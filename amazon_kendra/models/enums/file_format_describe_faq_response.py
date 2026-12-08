from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileFormatDescribeFaqResponse(str, Enum):
    """The file format used for the FAQ file."""

    CSV = "CSV"
    CSV_WITH_HEADER = "CSV_WITH_HEADER"
    JSON = "JSON"

    __str__ = str.__str__


FileFormatDescribeFaqResponseOrStr: TypeAlias = Annotated[
    FileFormatDescribeFaqResponse | str, open_enum_validator(FileFormatDescribeFaqResponse)
]
