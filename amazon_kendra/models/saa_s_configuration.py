from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SaaSConfiguration(SdkBaseModel):
    organization_name: str = Field(alias="OrganizationName")
    """The name of the organization of the GitHub Enterprise Cloud (SaaS) account you want to connect to. You can find
    your organization name by logging into GitHub desktop and selecting Your organizations under your profile picture
    dropdown."""

    host_url: str = Field(alias="HostUrl")
    """The GitHub host URL or API endpoint URL. For example, https://api.github.com."""


class SaaSConfigurationDict(TypedDict):
    organization_name: str
    host_url: str
