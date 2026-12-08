from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_units_configuration import CapacityUnitsConfiguration, CapacityUnitsConfigurationDict
from .document_metadata_configuration import DocumentMetadataConfiguration, DocumentMetadataConfigurationDict
from .enums.user_context_policy_update_index_request import UserContextPolicyUpdateIndexRequestOrStr
from .user_group_resolution_configuration import UserGroupResolutionConfiguration, UserGroupResolutionConfigurationDict
from .user_token_configuration import UserTokenConfiguration, UserTokenConfigurationDict


class UpdateIndexRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the index you want to update."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A new name for the index."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """An Identity and Access Management (IAM) role that gives Amazon Kendra permission to access Amazon CloudWatch logs
    and metrics."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A new description for the index."""

    document_metadata_configuration_updates: Optional[list[DocumentMetadataConfiguration]] = Field(
        default=UNSET, alias="DocumentMetadataConfigurationUpdates"
    )
    """The document metadata configuration you want to update for the index. Document metadata are fields or attributes
    associated with your documents. For example, the company department name associated with each document."""

    capacity_units: Optional[CapacityUnitsConfiguration] = Field(default=UNSET, alias="CapacityUnits")
    user_token_configurations: Optional[list[UserTokenConfiguration]] = Field(
        default=UNSET, alias="UserTokenConfigurations"
    )
    """The user token configuration. If you're using an Amazon Kendra Gen AI Enterprise Edition index and you try to use
    UserTokenConfigurations to configure user context policy, Amazon Kendra returns a ValidationException error."""

    user_context_policy: Optional[UserContextPolicyUpdateIndexRequestOrStr] = Field(
        default=UNSET, alias="UserContextPolicy"
    )
    """The user context policy. If you're using an Amazon Kendra Gen AI Enterprise Edition index, you can only use
    ATTRIBUTE_FILTER to filter search results by user context. If you're using an Amazon Kendra Gen AI Enterprise
    Edition index and you try to use USER_TOKEN to configure user context policy, Amazon Kendra returns a
    ValidationException error."""

    user_group_resolution_configuration: Optional[UserGroupResolutionConfiguration] = Field(
        default=UNSET, alias="UserGroupResolutionConfiguration"
    )


class UpdateIndexRequestDict(TypedDict):
    id: str
    name: NotRequired[str]
    role_arn: NotRequired[str]
    description: NotRequired[str]
    document_metadata_configuration_updates: NotRequired[list[DocumentMetadataConfigurationDict]]
    capacity_units: NotRequired[CapacityUnitsConfigurationDict]
    user_token_configurations: NotRequired[list[UserTokenConfigurationDict]]
    user_context_policy: NotRequired[UserContextPolicyUpdateIndexRequestOrStr]
    user_group_resolution_configuration: NotRequired[UserGroupResolutionConfigurationDict]
