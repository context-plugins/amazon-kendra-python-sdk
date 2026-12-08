from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateAccessControlConfigurationResponse(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the access control configuration for your documents in an index."""


class CreateAccessControlConfigurationResponseDict(TypedDict):
    id: str
