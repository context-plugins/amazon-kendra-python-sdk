from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_to_index_field_mapping import DataSourceToIndexFieldMapping, DataSourceToIndexFieldMappingDict
from .data_source_vpc_configuration import DataSourceVpcConfiguration, DataSourceVpcConfigurationDict
from .enums.slack_entity_list import SlackEntityListOrStr


class SlackConfiguration(SdkBaseModel):
    team_id: str = Field(alias="TeamId")
    """The identifier of the team in the Slack workspace. For example, T0123456789. You can find your team ID in the URL
    of the main page of your Slack workspace. When you log in to Slack via a browser, you are directed to the URL of the
    main page. For example, https://app.slack.com/client/T0123456789/...."""

    secret_arn: str = Field(alias="SecretArn")
    """The Amazon Resource Name (ARN) of an Secrets Manager secret that contains the key-value pairs required to connect
    to your Slack workspace team. The secret must contain a JSON structure with the following keys: slackToken—The user
    or bot token created in Slack. For more information on creating a token in Slack, see Authentication for a Slack
    data source."""

    vpc_configuration: Optional[DataSourceVpcConfiguration] = Field(default=UNSET, alias="VpcConfiguration")
    slack_entity_list: list[SlackEntityListOrStr] = Field(alias="SlackEntityList")
    """Specify whether to index public channels, private channels, group messages, and direct messages. You can specify
    one or more of these options."""

    use_change_log: Optional[bool] = Field(default=UNSET, alias="UseChangeLog")
    """TRUE to use the Slack change log to determine which documents require updating in the index. Depending on the
    Slack change log's size, it may take longer for Amazon Kendra to use the change log than to scan all of your
    documents in Slack."""

    crawl_bot_message: Optional[bool] = Field(default=UNSET, alias="CrawlBotMessage")
    """TRUE to index bot messages from your Slack workspace team."""

    exclude_archived: Optional[bool] = Field(default=UNSET, alias="ExcludeArchived")
    """TRUE to exclude archived messages to index from your Slack workspace team."""

    since_crawl_date: str = Field(alias="SinceCrawlDate")
    """The date to start crawling your data from your Slack workspace team. The date must follow this format:
    yyyy-mm-dd."""

    look_back_period: Optional[int] = Field(default=UNSET, alias="LookBackPeriod")
    """The number of hours for change log to look back from when you last synchronized your data. You can look back up
    to 7 days or 168 hours. Change log updates your index only if new content was added since you last synced your data.
    Updated or deleted content from before you last synced does not get updated in your index. To capture updated or
    deleted content before you last synced, set the LookBackPeriod to the number of hours you want change log to look
    back."""

    private_channel_filter: Optional[list[str]] = Field(default=UNSET, alias="PrivateChannelFilter")
    """The list of private channel names from your Slack workspace team. You use this if you want to index specific
    private channels, not all private channels. You can also use regular expression patterns to filter private
    channels."""

    public_channel_filter: Optional[list[str]] = Field(default=UNSET, alias="PublicChannelFilter")
    """The list of public channel names to index from your Slack workspace team. You use this if you want to index
    specific public channels, not all public channels. You can also use regular expression patterns to filter public
    channels."""

    inclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="InclusionPatterns")
    """A list of regular expression patterns to include certain attached files in your Slack workspace team. Files that
    match the patterns are included in the index. Files that don't match the patterns are excluded from the index. If a
    file matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the file isn't
    included in the index."""

    exclusion_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExclusionPatterns")
    """A list of regular expression patterns to exclude certain attached files in your Slack workspace team. Files that
    match the patterns are excluded from the index. Files that don’t match the patterns are included in the index. If a
    file matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the file isn't
    included in the index."""

    field_mappings: Optional[list[DataSourceToIndexFieldMapping]] = Field(default=UNSET, alias="FieldMappings")
    """A list of DataSourceToIndexFieldMapping objects that map Slack data source attributes or field names to Amazon
    Kendra index field names. To create custom fields, use the UpdateIndex API before you map to Slack fields. For more
    information, see Mapping data source fields. The Slack data source field names must exist in your Slack custom
    metadata."""


class SlackConfigurationDict(TypedDict):
    team_id: str
    secret_arn: str
    vpc_configuration: NotRequired[DataSourceVpcConfigurationDict]
    slack_entity_list: list[SlackEntityListOrStr]
    use_change_log: NotRequired[bool]
    crawl_bot_message: NotRequired[bool]
    exclude_archived: NotRequired[bool]
    since_crawl_date: str
    look_back_period: NotRequired[int]
    private_channel_filter: NotRequired[list[str]]
    public_channel_filter: NotRequired[list[str]]
    inclusion_patterns: NotRequired[list[str]]
    exclusion_patterns: NotRequired[list[str]]
    field_mappings: NotRequired[list[DataSourceToIndexFieldMappingDict]]
