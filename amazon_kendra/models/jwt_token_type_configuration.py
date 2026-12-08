from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_location import KeyLocationOrStr


class JwtTokenTypeConfiguration(SdkBaseModel):
    key_location: KeyLocationOrStr = Field(alias="KeyLocation")
    """The location of the key."""

    url: Optional[str] = Field(default=UNSET, alias="URL")
    """The signing key URL."""

    secret_manager_arn: Optional[str] = Field(default=UNSET, alias="SecretManagerArn")
    """The Amazon Resource Name (arn) of the secret."""

    user_name_attribute_field: Optional[str] = Field(default=UNSET, alias="UserNameAttributeField")
    """The user name attribute field."""

    group_attribute_field: Optional[str] = Field(default=UNSET, alias="GroupAttributeField")
    """The group attribute field."""

    issuer: Optional[str] = Field(default=UNSET, alias="Issuer")
    """The issuer of the token."""

    claim_regex: Optional[str] = Field(default=UNSET, alias="ClaimRegex")
    """The regular expression that identifies the claim."""


class JwtTokenTypeConfigurationDict(TypedDict):
    key_location: KeyLocationOrStr
    url: NotRequired[str]
    secret_manager_arn: NotRequired[str]
    user_name_attribute_field: NotRequired[str]
    group_attribute_field: NotRequired[str]
    issuer: NotRequired[str]
    claim_regex: NotRequired[str]
