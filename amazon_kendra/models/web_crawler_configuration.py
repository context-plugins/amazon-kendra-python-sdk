from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_configuration import AuthenticationConfiguration, AuthenticationConfigurationDict
from .proxy_configuration import ProxyConfiguration, ProxyConfigurationDict
from .urls import Urls, UrlsDict


class WebCrawlerConfiguration(SdkBaseModel):
    urls: Urls = Field(alias="Urls")
    crawl_depth: Optional[int] = Field(default=UNSET, alias="CrawlDepth")
    """The 'depth' or number of levels from the seed level to crawl. For example, the seed URL page is depth 1 and any
    hyperlinks on this page that are also crawled are depth 2."""

    max_links_per_page: Optional[int] = Field(default=UNSET, alias="MaxLinksPerPage")
    """The maximum number of URLs on a web page to include when crawling a website. This number is per web page. As a
    website’s web pages are crawled, any URLs the web pages link to are also crawled. URLs on a web page are crawled in
    order of appearance. The default maximum links per page is 100."""

    max_content_size_per_page_in_mega_bytes: Optional[float] = Field(
        default=UNSET, alias="MaxContentSizePerPageInMegaBytes"
    )
    """The maximum size (in MB) of a web page or attachment to crawl. Files larger than this size (in MB) are
    skipped/not crawled. The default maximum size of a web page or attachment is set to 50 MB."""

    max_urls_per_minute_crawl_rate: Optional[int] = Field(default=UNSET, alias="MaxUrlsPerMinuteCrawlRate")
    """The maximum number of URLs crawled per website host per minute. A minimum of one URL is required. The default
    maximum number of URLs crawled per website host per minute is 300."""

    url_inclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="UrlInclusionPatterns")
    """A list of regular expression patterns to include certain URLs to crawl. URLs that match the patterns are included
    in the index. URLs that don't match the patterns are excluded from the index. If a URL matches both an inclusion and
    exclusion pattern, the exclusion pattern takes precedence and the URL file isn't included in the index."""

    url_exclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="UrlExclusionPatterns")
    """A list of regular expression patterns to exclude certain URLs to crawl. URLs that match the patterns are excluded
    from the index. URLs that don't match the patterns are included in the index. If a URL matches both an inclusion and
    exclusion pattern, the exclusion pattern takes precedence and the URL file isn't included in the index."""

    proxy_configuration: Optional[ProxyConfiguration] = Field(default=UNSET, alias="ProxyConfiguration")
    authentication_configuration: Optional[AuthenticationConfiguration] = Field(
        default=UNSET, alias="AuthenticationConfiguration"
    )


class WebCrawlerConfigurationDict(TypedDict):
    urls: UrlsDict
    crawl_depth: NotRequired[int]
    max_links_per_page: NotRequired[int]
    max_content_size_per_page_in_mega_bytes: NotRequired[float]
    max_urls_per_minute_crawl_rate: NotRequired[int]
    url_inclusion_patterns: NotRequired[list[str]]
    url_exclusion_patterns: NotRequired[list[str]]
    proxy_configuration: NotRequired[ProxyConfigurationDict]
    authentication_configuration: NotRequired[AuthenticationConfigurationDict]
