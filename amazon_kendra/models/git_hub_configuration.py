from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict
from .data_source_vpc_configuration import DataSourceVpcConfiguration, DataSourceVpcConfigurationDict
from .enums.type_git_hub_configuration import TypeGitHubConfigurationOrStr
from .git_hub_document_crawl_properties import GitHubDocumentCrawlProperties, GitHubDocumentCrawlPropertiesDict
from .on_premise_configuration import OnPremiseConfiguration, OnPremiseConfigurationDict
from .saa_s_configuration import SaaSConfiguration, SaaSConfigurationDict


class GitHubConfiguration(SdkBaseModel):
    saa_s_configuration: Optional[SaaSConfiguration] = Field(default=UNSET, alias="SaaSConfiguration")
    on_premise_configuration: Optional[OnPremiseConfiguration] = Field(default=UNSET, alias="OnPremiseConfiguration")
    type_: Optional[TypeGitHubConfigurationOrStr] = Field(default=UNSET, alias="Type")
    """The type of GitHub service you want to connect to—GitHub Enterprise Cloud (SaaS) or GitHub Enterprise Server (on
    premises)."""

    secret_arn: str = Field(alias="SecretArn")
    """The Amazon Resource Name (ARN) of an Secrets Manager secret that contains the key-value pairs required to connect
    to your GitHub. The secret must contain a JSON structure with the following keys: personalToken—The access token
    created in GitHub. For more information on creating a token in GitHub, see Using a GitHub data source."""

    use_change_log: Optional[bool] = Field(default=UNSET, alias="UseChangeLog")
    """TRUE to use the GitHub change log to determine which documents require updating in the index. Depending on the
    GitHub change log's size, it may take longer for Amazon Kendra to use the change log than to scan all of your
    documents in GitHub."""

    git_hub_document_crawl_properties: Optional[GitHubDocumentCrawlProperties] = Field(
        default=UNSET, alias="GitHubDocumentCrawlProperties"
    )
    repository_filter: Optional[list[str]] = Field(default=UNSET, alias="RepositoryFilter")
    """A list of names of the specific repositories you want to index."""

    inclusion_folder_name_patterns: Optional[list[str]] = Field(default=UNSET, alias="InclusionFolderNamePatterns")
    """A list of regular expression patterns to include certain folder names in your GitHub repository or repositories.
    Folder names that match the patterns are included in the index. Folder names that don't match the patterns are
    excluded from the index. If a folder matches both an inclusion and exclusion pattern, the exclusion pattern takes
    precedence and the folder isn't included in the index."""

    inclusion_file_type_patterns: Optional[list[str]] = Field(default=UNSET, alias="InclusionFileTypePatterns")
    """A list of regular expression patterns to include certain file types in your GitHub repository or repositories.
    File types that match the patterns are included in the index. File types that don't match the patterns are excluded
    from the index. If a file matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence
    and the file isn't included in the index."""

    inclusion_file_name_patterns: Optional[list[str]] = Field(default=UNSET, alias="InclusionFileNamePatterns")
    """A list of regular expression patterns to include certain file names in your GitHub repository or repositories.
    File names that match the patterns are included in the index. File names that don't match the patterns are excluded
    from the index. If a file matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence
    and the file isn't included in the index."""

    exclusion_folder_name_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExclusionFolderNamePatterns")
    """A list of regular expression patterns to exclude certain folder names in your GitHub repository or repositories.
    Folder names that match the patterns are excluded from the index. Folder names that don't match the patterns are
    included in the index. If a folder matches both an exclusion and inclusion pattern, the exclusion pattern takes
    precedence and the folder isn't included in the index."""

    exclusion_file_type_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExclusionFileTypePatterns")
    """A list of regular expression patterns to exclude certain file types in your GitHub repository or repositories.
    File types that match the patterns are excluded from the index. File types that don't match the patterns are
    included in the index. If a file matches both an exclusion and inclusion pattern, the exclusion pattern takes
    precedence and the file isn't included in the index."""

    exclusion_file_name_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExclusionFileNamePatterns")
    """A list of regular expression patterns to exclude certain file names in your GitHub repository or repositories.
    File names that match the patterns are excluded from the index. File names that don't match the patterns are
    included in the index. If a file matches both an exclusion and inclusion pattern, the exclusion pattern takes
    precedence and the file isn't included in the index."""

    vpc_configuration: Optional[DataSourceVpcConfiguration] = Field(default=UNSET, alias="VpcConfiguration")
    git_hub_repository_configuration_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="GitHubRepositoryConfigurationFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map GitHub repository attributes or field names to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to GitHub fields. For more
    information, see Mapping data source fields. The GitHub data source field names must exist in your GitHub custom
    metadata."""

    git_hub_commit_configuration_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="GitHubCommitConfigurationFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of GitHub commits to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to GitHub fields. For more
    information, see Mapping data source fields. The GitHub data source field names must exist in your GitHub custom
    metadata."""

    git_hub_issue_document_configuration_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="GitHubIssueDocumentConfigurationFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of GitHub issues to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to GitHub fields. For more
    information, see Mapping data source fields. The GitHub data source field names must exist in your GitHub custom
    metadata."""

    git_hub_issue_comment_configuration_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="GitHubIssueCommentConfigurationFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of GitHub issue comments to
    Amazon Kendra index field names. To create custom fields, use the UpdateIndex API before you map to GitHub fields.
    For more information, see Mapping data source fields. The GitHub data source field names must exist in your GitHub
    custom metadata."""

    git_hub_issue_attachment_configuration_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="GitHubIssueAttachmentConfigurationFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of GitHub issue attachments to
    Amazon Kendra index field names. To create custom fields, use the UpdateIndex API before you map to GitHub fields.
    For more information, see Mapping data source fields. The GitHub data source field names must exist in your GitHub
    custom metadata."""

    git_hub_pull_request_comment_configuration_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="GitHubPullRequestCommentConfigurationFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of GitHub pull request
    comments to Amazon Kendra index field names. To create custom fields, use the UpdateIndex API before you map to
    GitHub fields. For more information, see Mapping data source fields. The GitHub data source field names must exist
    in your GitHub custom metadata."""

    git_hub_pull_request_document_configuration_field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(
        default=UNSET, alias="GitHubPullRequestDocumentConfigurationFieldMappings"
    )
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of GitHub pull requests to
    Amazon Kendra index field names. To create custom fields, use the UpdateIndex API before you map to GitHub fields.
    For more information, see Mapping data source fields. The GitHub data source field names must exist in your GitHub
    custom metadata."""

    git_hub_pull_request_document_attachment_configuration_field_mappings: Optional[
        list[DataSourceToIndexFieldMapping]
    ] = Field(default=UNSET, alias="GitHubPullRequestDocumentAttachmentConfigurationFieldMappings")
    """A list of DataSourceToIndexFieldMapping objects that map attributes or field names of GitHub pull request
    attachments to Amazon Kendra index field names. To create custom fields, use the UpdateIndex API before you map to
    GitHub fields. For more information, see Mapping data source fields. The GitHub data source field names must exist
    in your GitHub custom metadata."""


class GitHubConfigurationDict(TypedDict):
    saa_s_configuration: NotRequired[SaaSConfigurationDict]
    on_premise_configuration: NotRequired[OnPremiseConfigurationDict]
    type_: NotRequired[TypeGitHubConfigurationOrStr]
    secret_arn: str
    use_change_log: NotRequired[bool]
    git_hub_document_crawl_properties: NotRequired[GitHubDocumentCrawlPropertiesDict]
    repository_filter: NotRequired[list[str]]
    inclusion_folder_name_patterns: NotRequired[list[str]]
    inclusion_file_type_patterns: NotRequired[list[str]]
    inclusion_file_name_patterns: NotRequired[list[str]]
    exclusion_folder_name_patterns: NotRequired[list[str]]
    exclusion_file_type_patterns: NotRequired[list[str]]
    exclusion_file_name_patterns: NotRequired[list[str]]
    vpc_configuration: NotRequired[DataSourceVpcConfigurationDict]
    git_hub_repository_configuration_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    git_hub_commit_configuration_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    git_hub_issue_document_configuration_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    git_hub_issue_comment_configuration_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    git_hub_issue_attachment_configuration_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    git_hub_pull_request_comment_configuration_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    git_hub_pull_request_document_configuration_field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
    git_hub_pull_request_document_attachment_configuration_field_mappings: NotRequired[
        list[DataSourceToIndexFieldMappingDict]
    ]
