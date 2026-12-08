from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .confluence_attachment_configuration import (
    ConfluenceAttachmentConfiguration,
    ConfluenceAttachmentConfigurationDict,
)
from .confluence_blog_configuration import ConfluenceBlogConfiguration, ConfluenceBlogConfigurationDict
from .confluence_page_configuration import ConfluencePageConfiguration, ConfluencePageConfigurationDict
from .confluence_space_configuration import ConfluenceSpaceConfiguration, ConfluenceSpaceConfigurationDict
from .data_source_vpc_configuration import DataSourceVpcConfiguration, DataSourceVpcConfigurationDict
from .enums.authentication_type import AuthenticationTypeOrStr
from .enums.version import VersionOrStr
from .proxy_configuration import ProxyConfiguration, ProxyConfigurationDict


class ConfluenceConfiguration(SdkBaseModel):
    server_url: str = Field(alias="ServerUrl")
    """The URL of your Confluence instance. Use the full URL of the server. For example,
    https://server.example.com:port/. You can also use an IP address, for example, https://192.168.1.113/."""

    secret_arn: str = Field(alias="SecretArn")
    """The Amazon Resource Name (ARN) of an Secrets Manager secret that contains the user name and password required to
    connect to the Confluence instance. If you use Confluence Cloud, you use a generated API token as the password. You
    can also provide authentication credentials in the form of a personal access token. For more information, see Using
    a Confluence data source."""

    version: VersionOrStr = Field(alias="Version")
    """The version or the type of Confluence installation to connect to."""

    space_configuration: Optional[ConfluenceSpaceConfiguration] = Field(default=UNSET, alias="SpaceConfiguration")
    page_configuration: Optional[ConfluencePageConfiguration] = Field(default=UNSET, alias="PageConfiguration")
    blog_configuration: Optional[ConfluenceBlogConfiguration] = Field(default=UNSET, alias="BlogConfiguration")
    attachment_configuration: Optional[ConfluenceAttachmentConfiguration] = Field(
        default=UNSET, alias="AttachmentConfiguration"
    )
    vpc_configuration: Optional[DataSourceVpcConfiguration] = Field(default=UNSET, alias="VpcConfiguration")
    inclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="InclusionPatterns")
    """A list of regular expression patterns to include certain blog posts, pages, spaces, or attachments in your
    Confluence. Content that matches the patterns are included in the index. Content that doesn't match the patterns is
    excluded from the index. If content matches both an inclusion and exclusion pattern, the exclusion pattern takes
    precedence and the content isn't included in the index."""

    exclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExclusionPatterns")
    """A list of regular expression patterns to exclude certain blog posts, pages, spaces, or attachments in your
    Confluence. Content that matches the patterns are excluded from the index. Content that doesn't match the patterns
    is included in the index. If content matches both an inclusion and exclusion pattern, the exclusion pattern takes
    precedence and the content isn't included in the index."""

    proxy_configuration: Optional[ProxyConfiguration] = Field(default=UNSET, alias="ProxyConfiguration")
    authentication_type: Optional[AuthenticationTypeOrStr] = Field(default=UNSET, alias="AuthenticationType")
    """Whether you want to connect to Confluence using basic authentication of user name and password, or a personal
    access token. You can use a personal access token for Confluence Server."""


class ConfluenceConfigurationDict(TypedDict):
    server_url: str
    secret_arn: str
    version: VersionOrStr
    space_configuration: NotRequired[ConfluenceSpaceConfigurationDict]
    page_configuration: NotRequired[ConfluencePageConfigurationDict]
    blog_configuration: NotRequired[ConfluenceBlogConfigurationDict]
    attachment_configuration: NotRequired[ConfluenceAttachmentConfigurationDict]
    vpc_configuration: NotRequired[DataSourceVpcConfigurationDict]
    inclusion_patterns: NotRequired[list[str]]
    exclusion_patterns: NotRequired[list[str]]
    proxy_configuration: NotRequired[ProxyConfigurationDict]
    authentication_type: NotRequired[AuthenticationTypeOrStr]
