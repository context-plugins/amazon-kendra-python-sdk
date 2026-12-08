from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConnectionConfiguration(SdkBaseModel):
    database_host: str = Field(alias="DatabaseHost")
    """The name of the host for the database. Can be either a string (host.subdomain.domain.tld) or an IPv4 or IPv6
    address."""

    database_port: int = Field(alias="DatabasePort")
    """The port that the database uses for connections."""

    database_name: str = Field(alias="DatabaseName")
    """The name of the database containing the document data."""

    table_name: str = Field(alias="TableName")
    """The name of the table that contains the document data."""

    secret_arn: str = Field(alias="SecretArn")
    """The Amazon Resource Name (ARN) of an Secrets Manager secret that stores the credentials. The credentials should
    be a user-password pair. For more information, see Using a Database Data Source. For more information about Secrets
    Manager, see What Is Secrets Manager in the Secrets Manager user guide."""


class ConnectionConfigurationDict(TypedDict):
    database_host: str
    database_port: int
    database_name: str
    table_name: str
    secret_arn: str
