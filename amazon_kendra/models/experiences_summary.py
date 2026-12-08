from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_experiences_summary import StatusExperiencesSummaryOrStr
from .experience_endpoint import ExperienceEndpoint, ExperienceEndpointDict


class ExperiencesSummary(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of your Amazon Kendra experience."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of your Amazon Kendra experience."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The Unix timestamp when your Amazon Kendra experience was created."""

    status: Optional[StatusExperiencesSummaryOrStr] = Field(default=UNSET, alias="Status")
    """The processing status of your Amazon Kendra experience."""

    endpoints: Optional[list[ExperienceEndpoint]] = Field(default=UNSET, alias="Endpoints")
    """The endpoint URLs for your Amazon Kendra experiences. The URLs are unique and fully hosted by Amazon Web
    Services."""


class ExperiencesSummaryDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusExperiencesSummaryOrStr]
    endpoints: NotRequired[list[ExperienceEndpointDict]]
