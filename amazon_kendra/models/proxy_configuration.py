from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProxyConfiguration(SdkBaseModel):
    host: str = Field(alias="Host")
    """The name of the website host you want to connect to via a web proxy server. For example, the host name of
    https://a.example.com/page1.html is "a.example.com"."""

    port: int = Field(alias="Port")
    """The port number of the website host you want to connect to via a web proxy server. For example, the port for
    https://a.example.com/page1.html is 443, the standard port for HTTPS."""

    credentials: Optional[str] = Field(default=UNSET, alias="Credentials")
    """The Amazon Resource Name (ARN) of an Secrets Manager secret. You create a secret to store your credentials in
    Secrets Manager The credentials are optional. You use a secret if web proxy credentials are required to connect to a
    website host. Amazon Kendra currently support basic authentication to connect to a web proxy server. The secret
    stores your credentials."""


class ProxyConfigurationDict(TypedDict):
    host: str
    port: int
    credentials: NotRequired[str]
