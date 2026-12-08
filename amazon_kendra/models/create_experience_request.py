from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experience_configuration import ExperienceConfiguration, ExperienceConfigurationDict


class CreateExperienceRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """A name for your Amazon Kendra experience."""

    index_id: str = Field(alias="IndexId")
    """The identifier of the index for your Amazon Kendra experience."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of an IAM role with permission to access Query API, GetQuerySuggestions API, and
    other required APIs. The role also must include permission to access IAM Identity Center that stores your user and
    group information. For more information, see IAM access roles for Amazon Kendra."""

    configuration: Optional[ExperienceConfiguration] = Field(default=UNSET, alias="Configuration")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for your Amazon Kendra experience."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A token that you provide to identify the request to create your Amazon Kendra experience. Multiple calls to the
    CreateExperience API with the same client token creates only one Amazon Kendra experience."""


class CreateExperienceRequestDict(TypedDict):
    name: str
    index_id: str
    role_arn: NotRequired[str]
    configuration: NotRequired[ExperienceConfigurationDict]
    description: NotRequired[str]
    client_token: NotRequired[str]
