from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .json_token_type_configuration import JsonTokenTypeConfiguration, JsonTokenTypeConfigurationDict
from .jwt_token_type_configuration import JwtTokenTypeConfiguration, JwtTokenTypeConfigurationDict


class UserTokenConfiguration(SdkBaseModel):
    jwt_token_type_configuration: Optional[JwtTokenTypeConfiguration] = Field(
        default=UNSET, alias="JwtTokenTypeConfiguration"
    )
    json_token_type_configuration: Optional[JsonTokenTypeConfiguration] = Field(
        default=UNSET, alias="JsonTokenTypeConfiguration"
    )


class UserTokenConfigurationDict(TypedDict):
    jwt_token_type_configuration: NotRequired[JwtTokenTypeConfigurationDict]
    json_token_type_configuration: NotRequired[JsonTokenTypeConfigurationDict]
