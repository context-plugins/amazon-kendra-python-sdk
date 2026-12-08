from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .experience_configuration import ExperienceConfiguration, ExperienceConfigurationDict


class UpdateExperienceRequest(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of your Amazon Kendra experience you want to update."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A new name for your Amazon Kendra experience."""

    index_id: str = Field(alias="IndexId")
    """The identifier of the index for your Amazon Kendra experience."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of an IAM role with permission to access the Query API, QuerySuggestions API,
    SubmitFeedback API, and IAM Identity Center that stores your users and groups information. For more information, see
    IAM roles for Amazon Kendra."""

    configuration: Optional[ExperienceConfiguration] = Field(default=UNSET, alias="Configuration")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A new description for your Amazon Kendra experience."""


class UpdateExperienceRequestDict(TypedDict):
    id: str
    name: NotRequired[str]
    index_id: str
    role_arn: NotRequired[str]
    configuration: NotRequired[ExperienceConfigurationDict]
    description: NotRequired[str]
