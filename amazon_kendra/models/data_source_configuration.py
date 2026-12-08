from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alfresco_configuration import AlfrescoConfiguration, AlfrescoConfigurationDict
from .box_configuration import BoxConfiguration, BoxConfigurationDict
from .confluence_configuration import ConfluenceConfiguration, ConfluenceConfigurationDict
from .database_configuration import DatabaseConfiguration, DatabaseConfigurationDict
from .fsx_configuration import FsxConfiguration, FsxConfigurationDict
from .git_hub_configuration import GitHubConfiguration, GitHubConfigurationDict
from .google_drive_configuration import GoogleDriveConfiguration, GoogleDriveConfigurationDict
from .jira_configuration import JiraConfiguration, JiraConfigurationDict
from .one_drive_configuration import OneDriveConfiguration, OneDriveConfigurationDict
from .quip_configuration import QuipConfiguration, QuipConfigurationDict
from .s3_data_source_configuration import S3DataSourceConfiguration, S3DataSourceConfigurationDict
from .salesforce_configuration import SalesforceConfiguration, SalesforceConfigurationDict
from .service_now_configuration import ServiceNowConfiguration, ServiceNowConfigurationDict
from .share_point_configuration import SharePointConfiguration, SharePointConfigurationDict
from .slack_configuration import SlackConfiguration, SlackConfigurationDict
from .template_configuration import TemplateConfiguration, TemplateConfigurationDict
from .web_crawler_configuration import WebCrawlerConfiguration, WebCrawlerConfigurationDict
from .work_docs_configuration import WorkDocsConfiguration, WorkDocsConfigurationDict


class DataSourceConfiguration(SdkBaseModel):
    s3_configuration: Optional[S3DataSourceConfiguration] = Field(default=UNSET, alias="S3Configuration")
    share_point_configuration: Optional[SharePointConfiguration] = Field(default=UNSET, alias="SharePointConfiguration")
    database_configuration: Optional[DatabaseConfiguration] = Field(default=UNSET, alias="DatabaseConfiguration")
    salesforce_configuration: Optional[SalesforceConfiguration] = Field(default=UNSET, alias="SalesforceConfiguration")
    one_drive_configuration: Optional[OneDriveConfiguration] = Field(default=UNSET, alias="OneDriveConfiguration")
    service_now_configuration: Optional[ServiceNowConfiguration] = Field(default=UNSET, alias="ServiceNowConfiguration")
    confluence_configuration: Optional[ConfluenceConfiguration] = Field(default=UNSET, alias="ConfluenceConfiguration")
    google_drive_configuration: Optional[GoogleDriveConfiguration] = Field(
        default=UNSET, alias="GoogleDriveConfiguration"
    )
    web_crawler_configuration: Optional[WebCrawlerConfiguration] = Field(default=UNSET, alias="WebCrawlerConfiguration")
    work_docs_configuration: Optional[WorkDocsConfiguration] = Field(default=UNSET, alias="WorkDocsConfiguration")
    fsx_configuration: Optional[FsxConfiguration] = Field(default=UNSET, alias="FsxConfiguration")
    slack_configuration: Optional[SlackConfiguration] = Field(default=UNSET, alias="SlackConfiguration")
    box_configuration: Optional[BoxConfiguration] = Field(default=UNSET, alias="BoxConfiguration")
    quip_configuration: Optional[QuipConfiguration] = Field(default=UNSET, alias="QuipConfiguration")
    jira_configuration: Optional[JiraConfiguration] = Field(default=UNSET, alias="JiraConfiguration")
    git_hub_configuration: Optional[GitHubConfiguration] = Field(default=UNSET, alias="GitHubConfiguration")
    alfresco_configuration: Optional[AlfrescoConfiguration] = Field(default=UNSET, alias="AlfrescoConfiguration")
    template_configuration: Optional[TemplateConfiguration] = Field(default=UNSET, alias="TemplateConfiguration")


class DataSourceConfigurationDict(TypedDict):
    s3_configuration: NotRequired[S3DataSourceConfigurationDict]
    share_point_configuration: NotRequired[SharePointConfigurationDict]
    database_configuration: NotRequired[DatabaseConfigurationDict]
    salesforce_configuration: NotRequired[SalesforceConfigurationDict]
    one_drive_configuration: NotRequired[OneDriveConfigurationDict]
    service_now_configuration: NotRequired[ServiceNowConfigurationDict]
    confluence_configuration: NotRequired[ConfluenceConfigurationDict]
    google_drive_configuration: NotRequired[GoogleDriveConfigurationDict]
    web_crawler_configuration: NotRequired[WebCrawlerConfigurationDict]
    work_docs_configuration: NotRequired[WorkDocsConfigurationDict]
    fsx_configuration: NotRequired[FsxConfigurationDict]
    slack_configuration: NotRequired[SlackConfigurationDict]
    box_configuration: NotRequired[BoxConfigurationDict]
    quip_configuration: NotRequired[QuipConfigurationDict]
    jira_configuration: NotRequired[JiraConfigurationDict]
    git_hub_configuration: NotRequired[GitHubConfigurationDict]
    alfresco_configuration: NotRequired[AlfrescoConfigurationDict]
    template_configuration: NotRequired[TemplateConfigurationDict]
