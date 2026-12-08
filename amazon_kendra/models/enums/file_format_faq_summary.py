from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileFormatFaqSummary(str, Enum):
    """The file type used to create the FAQ."""

    CSV = "CSV"
    CSV_WITH_HEADER = "CSV_WITH_HEADER"
    JSON = "JSON"

    __str__ = str.__str__


FileFormatFaqSummaryOrStr: TypeAlias = Annotated[FileFormatFaqSummary | str, open_enum_validator(FileFormatFaqSummary)]
