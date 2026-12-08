from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .seed_url_configuration import SeedUrlConfiguration, SeedUrlConfigurationDict
from .site_maps_configuration import SiteMapsConfiguration, SiteMapsConfigurationDict


class Urls(SdkBaseModel):
    seed_url_configuration: Optional[SeedUrlConfiguration] = Field(default=UNSET, alias="SeedUrlConfiguration")
    site_maps_configuration: Optional[SiteMapsConfiguration] = Field(default=UNSET, alias="SiteMapsConfiguration")


class UrlsDict(TypedDict):
    seed_url_configuration: NotRequired[SeedUrlConfigurationDict]
    site_maps_configuration: NotRequired[SiteMapsConfigurationDict]
