from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capacity_units_configuration import CapacityUnitsConfiguration, CapacityUnitsConfigurationDict
from .document_metadata_configuration import DocumentMetadataConfiguration, DocumentMetadataConfigurationDict
from .enums.edition_describe_index_response import EditionDescribeIndexResponseOrStr
from .enums.status_aws_kendra_frontend_service_indexes_api import StatusAwsKendraFrontendServiceIndexesApiOrStr
from .enums.user_context_policy_describe_index_response import UserContextPolicyDescribeIndexResponseOrStr
from .index_statistics import IndexStatistics, IndexStatisticsDict
from .server_side_encryption_configuration import (
    ServerSideEncryptionConfiguration,
    ServerSideEncryptionConfigurationDict,
)
from .user_group_resolution_configuration import UserGroupResolutionConfiguration, UserGroupResolutionConfigurationDict
from .user_token_configuration import UserTokenConfiguration, UserTokenConfigurationDict


class DescribeIndexResponse(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the index."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the index."""

    edition: Optional[EditionDescribeIndexResponseOrStr] = Field(default=UNSET, alias="Edition")
    """The Amazon Kendra edition used for the index. You decide the edition when you create the index."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that gives Amazon Kendra permission to write to your Amazon
    CloudWatch logs."""

    server_side_encryption_configuration: Optional[ServerSideEncryptionConfiguration] = Field(
        default=UNSET, alias="ServerSideEncryptionConfiguration"
    )
    status: Optional[StatusAwsKendraFrontendServiceIndexesApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the index. When the value is ACTIVE, the index is ready for use. If the Status field value
    is FAILED, the ErrorMessage field contains a message that explains why."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the index."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The Unix timestamp when the index was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The Unix timestamp when the index was last updated."""

    document_metadata_configurations: Optional[list[DocumentMetadataConfiguration]] = Field(
        default=UNSET, alias="DocumentMetadataConfigurations"
    )
    """Configuration information for document metadata or fields. Document metadata are fields or attributes associated
    with your documents. For example, the company department name associated with each document."""

    index_statistics: Optional[IndexStatistics] = Field(default=UNSET, alias="IndexStatistics")
    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """When the Status field value is FAILED, the ErrorMessage field contains a message that explains why."""

    capacity_units: Optional[CapacityUnitsConfiguration] = Field(default=UNSET, alias="CapacityUnits")
    user_token_configurations: Optional[list[UserTokenConfiguration]] = Field(
        default=UNSET, alias="UserTokenConfigurations"
    )
    """The user token configuration for the Amazon Kendra index."""

    user_context_policy: Optional[UserContextPolicyDescribeIndexResponseOrStr] = Field(
        default=UNSET, alias="UserContextPolicy"
    )
    """The user context policy for the Amazon Kendra index."""

    user_group_resolution_configuration: Optional[UserGroupResolutionConfiguration] = Field(
        default=UNSET, alias="UserGroupResolutionConfiguration"
    )


class DescribeIndexResponseDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    edition: NotRequired[EditionDescribeIndexResponseOrStr]
    role_arn: NotRequired[str]
    server_side_encryption_configuration: NotRequired[ServerSideEncryptionConfigurationDict]
    status: NotRequired[StatusAwsKendraFrontendServiceIndexesApiOrStr]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    document_metadata_configurations: NotRequired[list[DocumentMetadataConfigurationDict]]
    index_statistics: NotRequired[IndexStatisticsDict]
    error_message: NotRequired[str]
    capacity_units: NotRequired[CapacityUnitsConfigurationDict]
    user_token_configurations: NotRequired[list[UserTokenConfigurationDict]]
    user_context_policy: NotRequired[UserContextPolicyDescribeIndexResponseOrStr]
    user_group_resolution_configuration: NotRequired[UserGroupResolutionConfigurationDict]
