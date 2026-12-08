from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict
from .data_source_vpc_configuration import DataSourceVpcConfiguration, DataSourceVpcConfigurationDict
from .enums.issue_sub_entity_filter import IssueSubEntityFilterOrStr


class JiraConfiguration(SdkBaseModel):
    jira_account_url: str = Field(alias="JiraAccountUrl")
    """The URL of the Jira account. For example, company.atlassian.net."""

    secret_arn: str = Field(alias="SecretArn")
    """The Amazon Resource Name (ARN) of a secret in Secrets Manager contains the key-value pairs required to connect to
    your Jira data source. The secret must contain a JSON structure with the following keys: jiraId—The Jira user name
    or email. jiraCredentials—The Jira API token. For more information, see Using a Jira data source."""

    use_change_log: Optional[bool] = Field(default=UNSET, alias="UseChangeLog")
    """TRUE to use the Jira change log to determine which documents require updating in the index. Depending on the
    change log's size, it may take longer for Amazon Kendra to use the change log than to scan all of your documents in
    Jira."""

    project: Optional[list[str]] = Field(default=UNSET, alias="Project")
    """Specify which projects to crawl in your Jira data source. You can specify one or more Jira project IDs."""

    issue_type: Optional[list[str]] = Field(default=UNSET, alias="IssueType")
    """Specify which issue types to crawl in your Jira data source. You can specify one or more of these options to
    crawl."""

    status: Optional[list[str]] = Field(default=UNSET, alias="Status")
    """Specify which statuses to crawl in your Jira data source. You can specify one or more of these options to
    crawl."""

    issue_sub_entity_filter: Optional[list[IssueSubEntityFilterOrStr]] = Field(
        default=UNSET, alias="IssueSubEntityFilter"
    )
    """Specify whether to crawl comments, attachments, and work logs. You can specify one or more of these options."""

    attachment_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="AttachmentFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of Jira attachments to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to Jira fields. For more
    information, see Mapping data source fields. The Jira data source field names must exist in your Jira custom
    metadata."""

    comment_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="CommentFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of Jira comments to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to Jira fields. For more
    information, see Mapping data source fields. The Jira data source field names must exist in your Jira custom
    metadata."""

    issue_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="IssueFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of Jira issues to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to Jira fields. For more
    information, see Mapping data source fields. The Jira data source field names must exist in your Jira custom
    metadata."""

    project_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="ProjectFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of Jira projects to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to Jira fields. For more
    information, see Mapping data source fields. The Jira data source field names must exist in your Jira custom
    metadata."""

    work_log_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="WorkLogFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of Jira work logs to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to Jira fields. For more
    information, see Mapping data source fields. The Jira data source field names must exist in your Jira custom
    metadata."""

    inclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="InclusionPatterns")
    """A list of regular expression patterns to include certain file paths, file names, and file types in your Jira data
    source. Files that match the patterns are included in the index. Files that don't match the patterns are excluded
    from the index. If a file matches both an inclusion pattern and an exclusion pattern, the exclusion pattern takes
    precedence and the file isn't included in the index."""

    exclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExclusionPatterns")
    """A list of regular expression patterns to exclude certain file paths, file names, and file types in your Jira data
    source. Files that match the patterns are excluded from the index. Files that don’t match the patterns are included
    in the index. If a file matches both an inclusion pattern and an exclusion pattern, the exclusion pattern takes
    precedence and the file isn't included in the index."""

    vpc_configuration: Optional[DataSourceVpcConfiguration] = Field(default=UNSET, alias="VpcConfiguration")


class JiraConfigurationDict(TypedDict):
    jira_account_url: str
    secret_arn: str
    use_change_log: NotRequired[bool]
    project: NotRequired[list[str]]
    issue_type: NotRequired[list[str]]
    status: NotRequired[list[str]]
    issue_sub_entity_filter: NotRequired[list[IssueSubEntityFilterOrStr]]
    attachment_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    comment_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    issue_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    project_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    work_log_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    inclusion_patterns: NotRequired[list[str]]
    exclusion_patterns: NotRequired[list[str]]
    vpc_configuration: NotRequired[DataSourceVpcConfigurationDict]
