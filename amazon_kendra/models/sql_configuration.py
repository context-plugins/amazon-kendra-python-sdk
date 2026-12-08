from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.query_identifiers_enclosing_option import QueryIdentifiersEnclosingOptionOrStr


class SqlConfiguration(SdkBaseModel):
    query_identifiers_enclosing_option: Optional[QueryIdentifiersEnclosingOptionOrStr] = Field(
        default=UNSET, alias="QueryIdentifiersEnclosingOption"
    )
    """Determines whether Amazon Kendra encloses SQL identifiers for tables and column names in double quotes (") when
    making a database query. By default, Amazon Kendra passes SQL identifiers the way that they are entered into the
    data source configuration. It does not change the case of identifiers or enclose them in quotes. PostgreSQL
    internally converts uppercase characters to lower case characters in identifiers unless they are quoted. Choosing
    this option encloses identifiers in quotes so that PostgreSQL does not convert the character's case. For MySQL
    databases, you must enable the ansi_quotes"""


class SqlConfigurationDict(TypedDict):
    query_identifiers_enclosing_option: NotRequired[QueryIdentifiersEnclosingOptionOrStr]
