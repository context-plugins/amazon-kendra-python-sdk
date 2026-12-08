from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IssueSubEntityFilter(str, Enum):
    COMMENTS = "COMMENTS"
    ATTACHMENTS = "ATTACHMENTS"
    WORKLOGS = "WORKLOGS"

    __str__ = str.__str__


IssueSubEntityFilterOrStr: TypeAlias = Annotated[IssueSubEntityFilter | str, open_enum_validator(IssueSubEntityFilter)]
