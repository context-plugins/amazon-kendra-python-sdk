from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsKendraFrontendServiceDataSourcesApi(str, Enum):
    """The type of data source repository. For example, SHAREPOINT."""

    S3 = "S3"
    SHAREPOINT = "SHAREPOINT"
    DATABASE = "DATABASE"
    SALESFORCE = "SALESFORCE"
    ONEDRIVE = "ONEDRIVE"
    SERVICENOW = "SERVICENOW"
    CUSTOM = "CUSTOM"
    CONFLUENCE = "CONFLUENCE"
    GOOGLEDRIVE = "GOOGLEDRIVE"
    WEBCRAWLER = "WEBCRAWLER"
    WORKDOCS = "WORKDOCS"
    FSX = "FSX"
    SLACK = "SLACK"
    BOX = "BOX"
    QUIP = "QUIP"
    JIRA = "JIRA"
    GITHUB = "GITHUB"
    ALFRESCO = "ALFRESCO"
    TEMPLATE = "TEMPLATE"

    __str__ = str.__str__


TypeAwsKendraFrontendServiceDataSourcesApiOrStr: TypeAlias = Annotated[
    TypeAwsKendraFrontendServiceDataSourcesApi | str, open_enum_validator(TypeAwsKendraFrontendServiceDataSourcesApi)
]
