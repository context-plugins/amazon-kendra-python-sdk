from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .basic_authentication_configuration import BasicAuthenticationConfiguration, BasicAuthenticationConfigurationDict


class AuthenticationConfiguration(SdkBaseModel):
    basic_authentication: Optional[list[BasicAuthenticationConfiguration]] = Field(
        default=UNSET, alias="BasicAuthentication"
    )
    """The list of configuration information that's required to connect to and crawl a website host using basic
    authentication credentials. The list includes the name and port number of the website host."""


class AuthenticationConfigurationDict(TypedDict):
    basic_authentication: NotRequired[list[BasicAuthenticationConfigurationDict]]
