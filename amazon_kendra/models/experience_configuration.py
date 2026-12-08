from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .content_source_configuration import ContentSourceConfiguration, ContentSourceConfigurationDict
from .user_identity_configuration import UserIdentityConfiguration, UserIdentityConfigurationDict


class ExperienceConfiguration(SdkBaseModel):
    content_source_configuration: Optional[ContentSourceConfiguration] = Field(
        default=UNSET, alias="ContentSourceConfiguration"
    )
    user_identity_configuration: Optional[UserIdentityConfiguration] = Field(
        default=UNSET, alias="UserIdentityConfiguration"
    )


class ExperienceConfigurationDict(TypedDict):
    content_source_configuration: NotRequired[ContentSourceConfigurationDict]
    user_identity_configuration: NotRequired[UserIdentityConfigurationDict]
