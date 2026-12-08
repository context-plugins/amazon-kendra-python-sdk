from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DatabaseEngineType(str, Enum):
    """The type of database engine that runs the database."""

    RDS_AURORA_MYSQL = "RDS_AURORA_MYSQL"
    RDS_AURORA_POSTGRESQL = "RDS_AURORA_POSTGRESQL"
    RDS_MYSQL = "RDS_MYSQL"
    RDS_POSTGRESQL = "RDS_POSTGRESQL"

    __str__ = str.__str__


DatabaseEngineTypeOrStr: TypeAlias = Annotated[DatabaseEngineType | str, open_enum_validator(DatabaseEngineType)]
