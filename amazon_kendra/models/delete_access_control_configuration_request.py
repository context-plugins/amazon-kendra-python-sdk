from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAccessControlConfigurationRequest(SdkBaseModel):
    index_id: str = Field(alias="IndexId")
    """The identifier of the index for an access control configuration."""

    id: str = Field(alias="Id")
    """The identifier of the access control configuration you want to delete."""


class DeleteAccessControlConfigurationRequestDict(TypedDict):
    index_id: str
    id: str
