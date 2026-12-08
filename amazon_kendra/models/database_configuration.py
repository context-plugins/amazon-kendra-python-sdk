from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .acl_configuration import AclConfiguration, AclConfigurationDict
from .column_configuration import ColumnConfiguration, ColumnConfigurationDict
from .connection_configuration import ConnectionConfiguration, ConnectionConfigurationDict
from .data_source_vpc_configuration import DataSourceVpcConfiguration, DataSourceVpcConfigurationDict
from .enums.database_engine_type import DatabaseEngineTypeOrStr
from .sql_configuration import SqlConfiguration, SqlConfigurationDict


class DatabaseConfiguration(SdkBaseModel):
    database_engine_type: DatabaseEngineTypeOrStr = Field(alias="DatabaseEngineType")
    """The type of database engine that runs the database."""

    connection_configuration: ConnectionConfiguration = Field(alias="ConnectionConfiguration")
    vpc_configuration: Optional[DataSourceVpcConfiguration] = Field(default=UNSET, alias="VpcConfiguration")
    column_configuration: ColumnConfiguration = Field(alias="ColumnConfiguration")
    acl_configuration: Optional[AclConfiguration] = Field(default=UNSET, alias="AclConfiguration")
    sql_configuration: Optional[SqlConfiguration] = Field(default=UNSET, alias="SqlConfiguration")


class DatabaseConfigurationDict(TypedDict):
    database_engine_type: DatabaseEngineTypeOrStr
    connection_configuration: ConnectionConfigurationDict
    vpc_configuration: NotRequired[DataSourceVpcConfigurationDict]
    column_configuration: ColumnConfigurationDict
    acl_configuration: NotRequired[AclConfigurationDict]
    sql_configuration: NotRequired[SqlConfigurationDict]
