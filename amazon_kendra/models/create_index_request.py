from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.edition import EditionOrStr
from .enums.user_context_policy import UserContextPolicyOrStr
from .server_side_encryption_configuration import (
    ServerSideEncryptionConfiguration,
    ServerSideEncryptionConfigurationDict,
)
from .tag_model import TagModel, TagModelDict
from .user_group_resolution_configuration import UserGroupResolutionConfiguration, UserGroupResolutionConfigurationDict
from .user_token_configuration import UserTokenConfiguration, UserTokenConfigurationDict


class CreateIndexRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """A name for the index."""

    edition: Optional[EditionOrStr] = Field(default=UNSET, alias="Edition")
    """The Amazon Kendra edition to use for the index. Choose DEVELOPER_EDITION for indexes intended for development,
    testing, or proof of concept. Use ENTERPRISE_EDITION for production. Use GEN_AI_ENTERPRISE_EDITION for creating
    generative AI applications. Once you set the edition for an index, it can't be changed. The Edition parameter is
    optional. If you don't supply a value, the default is ENTERPRISE_EDITION. For more information on quota limits for
    Gen AI Enterprise Edition, Enterprise Edition, and Developer Edition indices, see Quotas."""

    role_arn: str = Field(alias="RoleArn")
    """The Amazon Resource Name (ARN) of an IAM role with permission to access your Amazon CloudWatch logs and metrics.
    For more information, see IAM access roles for Amazon Kendra."""

    server_side_encryption_configuration: Optional[ServerSideEncryptionConfiguration] = Field(
        default=UNSET, alias="ServerSideEncryptionConfiguration"
    )
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the index."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A token that you provide to identify the request to create an index. Multiple calls to the CreateIndex API with
    the same client token will create only one index."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs that identify or categorize the index. You can also use tags to help control access to
    the index. Tag keys and values can consist of Unicode letters, digits, white space, and any of the following
    symbols: _ . : / = + - @."""

    user_token_configurations: Optional[list[UserTokenConfiguration]] = Field(
        default=UNSET, alias="UserTokenConfigurations"
    )
    """The user token configuration. If you're using an Amazon Kendra Gen AI Enterprise Edition index and you try to use
    UserTokenConfigurations to configure user context policy, Amazon Kendra returns a ValidationException error."""

    user_context_policy: Optional[UserContextPolicyOrStr] = Field(default=UNSET, alias="UserContextPolicy")
    """The user context policy. If you're using an Amazon Kendra Gen AI Enterprise Edition index, you can only use
    ATTRIBUTE_FILTER to filter search results by user context. If you're using an Amazon Kendra Gen AI Enterprise
    Edition index and you try to use USER_TOKEN to configure user context policy, Amazon Kendra returns a
    ValidationException error. ATTRIBUTE_FILTER All indexed content is searchable and displayable for all users. If you
    want to filter search results on user context, you can use the attribute filters of _user_id and _group_ids or you
    can provide user and group information in UserCon"""

    user_group_resolution_configuration: Optional[UserGroupResolutionConfiguration] = Field(
        default=UNSET, alias="UserGroupResolutionConfiguration"
    )


class CreateIndexRequestDict(TypedDict):
    name: str
    edition: NotRequired[EditionOrStr]
    role_arn: str
    server_side_encryption_configuration: NotRequired[ServerSideEncryptionConfigurationDict]
    description: NotRequired[str]
    client_token: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    user_token_configurations: NotRequired[list[UserTokenConfigurationDict]]
    user_context_policy: NotRequired[UserContextPolicyOrStr]
    user_group_resolution_configuration: NotRequired[UserGroupResolutionConfigurationDict]
