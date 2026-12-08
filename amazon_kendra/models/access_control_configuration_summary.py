from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AccessControlConfigurationSummary(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the access control configuration."""


class AccessControlConfigurationSummaryDict(TypedDict):
    id: str
