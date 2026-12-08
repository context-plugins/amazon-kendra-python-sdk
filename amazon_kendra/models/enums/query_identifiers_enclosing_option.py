from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryIdentifiersEnclosingOption(str, Enum):
    """Determines whether Amazon Kendra encloses SQL identifiers for tables and column names in double quotes (") when
    making a database query. By default, Amazon Kendra passes SQL identifiers the way that they are entered into the
    data source configuration. It does not change the case of identifiers or enclose them in quotes. PostgreSQL
    internally converts uppercase characters to lower case characters in identifiers unless they are quoted. Choosing
    this option encloses identifiers in quotes so that PostgreSQL does not convert the character's case. For MySQL
    databases, you must enable the ansi_quotes"""

    DOUBLE_QUOTES = "DOUBLE_QUOTES"
    NONE = "NONE"

    __str__ = str.__str__


QueryIdentifiersEnclosingOptionOrStr: TypeAlias = Annotated[
    QueryIdentifiersEnclosingOption | str, open_enum_validator(QueryIdentifiersEnclosingOption)
]
