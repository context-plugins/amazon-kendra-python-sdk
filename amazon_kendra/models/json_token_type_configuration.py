from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class JsonTokenTypeConfiguration(SdkBaseModel):
    user_name_attribute_field: str = Field(alias="UserNameAttributeField")
    """The user name attribute field."""

    group_attribute_field: str = Field(alias="GroupAttributeField")
    """The group attribute field."""


class JsonTokenTypeConfigurationDict(TypedDict):
    user_name_attribute_field: str
    group_attribute_field: str
