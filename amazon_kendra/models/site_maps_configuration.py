from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SiteMapsConfiguration(SdkBaseModel):
    site_maps: list[str] = Field(alias="SiteMaps")
    """The list of sitemap URLs of the websites you want to crawl. The list can include a maximum of three sitemap
    URLs."""


class SiteMapsConfigurationDict(TypedDict):
    site_maps: list[str]
