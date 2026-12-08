from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BasicAuthenticationConfiguration(SdkBaseModel):
    host: str = Field(alias="Host")
    """The name of the website host you want to connect to using authentication credentials. For example, the host name
    of https://a.example.com/page1.html is "a.example.com"."""

    port: int = Field(alias="Port")
    """The port number of the website host you want to connect to using authentication credentials. For example, the
    port for https://a.example.com/page1.html is 443, the standard port for HTTPS."""

    credentials: str = Field(alias="Credentials")
    """The Amazon Resource Name (ARN) of an Secrets Manager secret. You create a secret to store your credentials in
    Secrets Manager You use a secret if basic authentication credentials are required to connect to a website. The
    secret stores your credentials of user name and password."""


class BasicAuthenticationConfigurationDict(TypedDict):
    host: str
    port: int
    credentials: str
