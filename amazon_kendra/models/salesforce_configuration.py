from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .salesforce_chatter_feed_configuration import (
    SalesforceChatterFeedConfiguration,
    SalesforceChatterFeedConfigurationDict,
)
from .salesforce_knowledge_article_configuration import (
    SalesforceKnowledgeArticleConfiguration,
    SalesforceKnowledgeArticleConfigurationDict,
)
from .salesforce_standard_object_attachment_configuration import (
    SalesforceStandardObjectAttachmentConfiguration,
    SalesforceStandardObjectAttachmentConfigurationDict,
)
from .salesforce_standard_object_configuration import (
    SalesforceStandardObjectConfiguration,
    SalesforceStandardObjectConfigurationDict,
)


class SalesforceConfiguration(SdkBaseModel):
    server_url: str = Field(alias="ServerUrl")
    """The instance URL for the Salesforce site that you want to index."""

    secret_arn: str = Field(alias="SecretArn")
    """The Amazon Resource Name (ARN) of an Secrets Managersecret that contains the key/value pairs required to connect
    to your Salesforce instance. The secret must contain a JSON structure with the following keys: authenticationUrl -
    The OAUTH endpoint that Amazon Kendra connects to get an OAUTH token. consumerKey - The application public key
    generated when you created your Salesforce application. consumerSecret - The application private key generated when
    you created your Salesforce application. password - The password associated with the user logging in to the
    Salesforce instance. securityToken -"""

    standard_object_configurations: Optional[list[SalesforceStandardObjectConfiguration]] = Field(
        default=UNSET, alias="StandardObjectConfigurations"
    )
    """Configuration of the Salesforce standard objects that Amazon Kendra indexes."""

    knowledge_article_configuration: Optional[SalesforceKnowledgeArticleConfiguration] = Field(
        default=UNSET, alias="KnowledgeArticleConfiguration"
    )
    chatter_feed_configuration: Optional[SalesforceChatterFeedConfiguration] = Field(
        default=UNSET, alias="ChatterFeedConfiguration"
    )
    crawl_attachments: Optional[bool] = Field(default=UNSET, alias="CrawlAttachments")
    """Indicates whether Amazon Kendra should index attachments to Salesforce objects."""

    standard_object_attachment_configuration: Optional[SalesforceStandardObjectAttachmentConfiguration] = Field(
        default=UNSET, alias="StandardObjectAttachmentConfiguration"
    )
    include_attachment_file_patterns: Optional[list[str]] = Field(default=UNSET, alias="IncludeAttachmentFilePatterns")
    """A list of regular expression patterns to include certain documents in your Salesforce. Documents that match the
    patterns are included in the index. Documents that don't match the patterns are excluded from the index. If a
    document matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the document
    isn't included in the index. The pattern is applied to the name of the attached file."""

    exclude_attachment_file_patterns: Optional[list[str]] = Field(default=UNSET, alias="ExcludeAttachmentFilePatterns")
    """A list of regular expression patterns to exclude certain documents in your Salesforce. Documents that match the
    patterns are excluded from the index. Documents that don't match the patterns are included in the index. If a
    document matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the document
    isn't included in the index. The pattern is applied to the name of the attached file."""


class SalesforceConfigurationDict(TypedDict):
    server_url: str
    secret_arn: str
    standard_object_configurations: NotRequired[list[SalesforceStandardObjectConfigurationDict]]
    knowledge_article_configuration: NotRequired[SalesforceKnowledgeArticleConfigurationDict]
    chatter_feed_configuration: NotRequired[SalesforceChatterFeedConfigurationDict]
    crawl_attachments: NotRequired[bool]
    standard_object_attachment_configuration: NotRequired[SalesforceStandardObjectAttachmentConfigurationDict]
    include_attachment_file_patterns: NotRequired[list[str]]
    exclude_attachment_file_patterns: NotRequired[list[str]]
