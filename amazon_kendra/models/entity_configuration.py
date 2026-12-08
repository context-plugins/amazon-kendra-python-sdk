from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.entity_type import EntityTypeOrStr


class EntityConfiguration(SdkBaseModel):
    entity_id: str = Field(alias="EntityId")
    """The identifier of a user or group in your IAM Identity Center identity source. For example, a user ID could be an
    email."""

    entity_type: EntityTypeOrStr = Field(alias="EntityType")
    """Specifies whether you are configuring a User or a Group."""


class EntityConfigurationDict(TypedDict):
    entity_id: str
    entity_type: EntityTypeOrStr
