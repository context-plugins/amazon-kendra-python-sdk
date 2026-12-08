from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileFormat(str, Enum):
    """The format of the FAQ input file. You can choose between a basic CSV format, a CSV format that includes customs
    attributes in a header, and a JSON format that includes custom attributes. The default format is CSV. The format
    must match the format of the file stored in the S3 bucket identified in the S3Path parameter. For more information,
    see Adding questions and answers."""

    CSV = "CSV"
    CSV_WITH_HEADER = "CSV_WITH_HEADER"
    JSON = "JSON"

    __str__ = str.__str__


FileFormatOrStr: TypeAlias = Annotated[FileFormat | str, open_enum_validator(FileFormat)]
