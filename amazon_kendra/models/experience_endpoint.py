from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.endpoint_type import EndpointTypeOrStr


class ExperienceEndpoint(SdkBaseModel):
    endpoint_type: Optional[EndpointTypeOrStr] = Field(default=UNSET, alias="EndpointType")
    """The type of endpoint for your Amazon Kendra experience. The type currently available is HOME, which is a unique
    and fully hosted URL to the home page of your Amazon Kendra experience."""

    endpoint: Optional[str] = Field(default=UNSET, alias="Endpoint")
    """The endpoint of your Amazon Kendra experience."""


class ExperienceEndpointDict(TypedDict):
    endpoint_type: NotRequired[EndpointTypeOrStr]
    endpoint: NotRequired[str]
