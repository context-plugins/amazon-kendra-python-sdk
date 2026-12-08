from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDataSourceSummary(str, Enum):
    """The type of the data source."""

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


TypeDataSourceSummaryOrStr: TypeAlias = Annotated[
    TypeDataSourceSummary | str, open_enum_validator(TypeDataSourceSummary)
]
