from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.web_crawler_mode import WebCrawlerModeOrStr


class SeedUrlConfiguration(SdkBaseModel):
    seed_urls: list[str] = Field(alias="SeedUrls")
    """The list of seed or starting point URLs of the websites you want to crawl. The list can include a maximum of 100
    seed URLs."""

    web_crawler_mode: Optional[WebCrawlerModeOrStr] = Field(default=UNSET, alias="WebCrawlerMode")
    """You can choose one of the following modes: HOST_ONLY—crawl only the website host names. For example, if the seed
    URL is "abc.example.com", then only URLs with host name "abc.example.com" are crawled. SUBDOMAINS—crawl the website
    host names with subdomains. For example, if the seed URL is "abc.example.com", then "a.abc.example.com" and
    "b.abc.example.com" are also crawled. EVERYTHING—crawl the website host names with subdomains and other domains that
    the web pages link to. The default mode is set to HOST_ONLY."""


class SeedUrlConfigurationDict(TypedDict):
    seed_urls: list[str]
    web_crawler_mode: NotRequired[WebCrawlerModeOrStr]
