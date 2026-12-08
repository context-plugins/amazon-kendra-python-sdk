from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_kendra_frontend_service_experience_api import StatusAwsKendraFrontendServiceExperienceApiOrStr
from .experience_configuration import ExperienceConfiguration, ExperienceConfigurationDict
from .experience_endpoint import ExperienceEndpoint, ExperienceEndpointDict


class DescribeExperienceResponse(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """Shows the identifier of your Amazon Kendra experience."""

    index_id: Optional[str] = Field(default=UNSET, alias="IndexId")
    """Shows the identifier of the index for your Amazon Kendra experience."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Shows the name of your Amazon Kendra experience."""

    endpoints: Optional[list[ExperienceEndpoint]] = Field(default=UNSET, alias="Endpoints")
    """Shows the endpoint URLs for your Amazon Kendra experiences. The URLs are unique and fully hosted by Amazon Web
    Services."""

    configuration: Optional[ExperienceConfiguration] = Field(default=UNSET, alias="Configuration")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The Unix timestamp when your Amazon Kendra experience was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The Unix timestamp when your Amazon Kendra experience was last updated."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Shows the description for your Amazon Kendra experience."""

    status: Optional[StatusAwsKendraFrontendServiceExperienceApiOrStr] = Field(default=UNSET, alias="Status")
    """The current processing status of your Amazon Kendra experience. When the status is ACTIVE, your Amazon Kendra
    experience is ready to use. When the status is FAILED, the ErrorMessage field contains the reason that this
    failed."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role with permission to access the Query API, QuerySuggestions API,
    SubmitFeedback API, and IAM Identity Center that stores your users and groups information."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The reason your Amazon Kendra experience could not properly process."""


class DescribeExperienceResponseDict(TypedDict):
    id: NotRequired[str]
    index_id: NotRequired[str]
    name: NotRequired[str]
    endpoints: NotRequired[list[ExperienceEndpointDict]]
    configuration: NotRequired[ExperienceConfigurationDict]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    status: NotRequired[StatusAwsKendraFrontendServiceExperienceApiOrStr]
    role_arn: NotRequired[str]
    error_message: NotRequired[str]
